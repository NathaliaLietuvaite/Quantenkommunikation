"""
pqms_falcon_audio/studio_synth_bench.py

End-to-end real 48 kHz / 24-bit WAV multitrack studio benchmark & verification
harness for PQMS-ODOS-MTSC-AUDIO-V3.0 on V-MAX-12 Node Alpha.

Synthesizes musical 4-stem PCM audio reproducing:
1. "The Blissfully Unaware" (Walking Bass, Finger Snaps, Contralto Formant Lead Vocal,
   and abrupt Fortissimo Brass Chorus entry colliding in 1.5-4.5 kHz vocal formants).
2. Forced Intro Padding (t=0.0s Zero-Intro Shunt), 140 BPM Loop Stagnation (ACOG Veto),
   37.2s Chunk Seam Wall (Bar-Aligned Bridge), and VL-4 Surgical 2-Bar In-Place ECO.

Every function McCabe CC <= 5, 0 semicolons, 0 tabs.
"""

from __future__ import annotations

import json
from pathlib import Path
import time
from typing import Any, Dict

import numpy as np

from pqms_falcon_audio.acog_arranger import AcogArranger, SongBlueprint
from pqms_falcon_audio.apll_lyric_grid import ApllLyricGrid, extract_drum_transients
from pqms_falcon_audio.crossover_sanctuary import FourBusCrossoverSanctuary
from pqms_falcon_audio.falcon_v7_hal import (
    FROZEN_FALCON_V702_PAPER_SHA256,
    FROZEN_MODEB_SPINE_GDS_SHA256,
    FalconV7VirtualHal,
    verify_rtl_reducer_parity,
)
from pqms_falcon_audio.surgical_bar_eco import SurgicalBarEcoEngine
from pqms_falcon_audio.wav_io import measure_audio_metrics, write_wav


def _synth_walking_bass_and_kick(t: np.ndarray, bpm: float) -> np.ndarray:
    """Generate punchy 4-on-the-floor kick transients + walking acoustic bass (<250 Hz)."""
    beat_hz = bpm / 60.0
    beat_phase = np.mod(t * beat_hz, 1.0)
    kick_env = np.exp(-beat_phase * 18.0)
    kick = 0.45 * kick_env * np.sin(2.0 * np.pi * (58.0 + 35.0 * kick_env) * t)
    notes = np.array([55.0, 65.41, 73.42, 82.41])
    idx = np.floor(t * beat_hz).astype(int) % 4
    f_bass = notes[idx]
    bass = 0.28 * (np.sin(2.0 * np.pi * f_bass * t) + 0.35 * np.sin(4.0 * np.pi * f_bass * t))
    return kick + bass


def _synth_rhodes_and_snaps(t: np.ndarray, bpm: float) -> np.ndarray:
    """Generate warm Rhodes mid-harmonic chords + off-beat finger snaps (250-1500 Hz)."""
    beat_hz = bpm / 60.0
    off_phase = np.mod(t * (beat_hz * 0.5) + 0.5, 1.0)
    rng = np.random.RandomState(20261209)
    snap_noise = rng.randn(t.size) * np.exp(-off_phase * 55.0)
    chord = (
        0.16 * np.sin(2.0 * np.pi * 440.0 * t)
        + 0.13 * np.sin(2.0 * np.pi * 523.25 * t)
        + 0.11 * np.sin(2.0 * np.pi * 659.25 * t)
    )
    trem = 0.80 + 0.20 * np.sin(2.0 * np.pi * 4.5 * t)
    return chord * trem + 0.22 * snap_noise


def _synth_contralto_vocal_formants(t: np.ndarray, bpm: float) -> np.ndarray:
    """Synthesize articulated contralto vocal phrase rich in 1.5-4.2 kHz singer formants."""
    vib = 5.2 * np.sin(2.0 * np.pi * 5.6 * t)
    f0 = 220.0 + vib
    syl_gate = 0.55 + 0.45 * np.sin(np.pi * np.mod(t * (bpm / 60.0), 1.0))
    carrier = np.zeros_like(t)
    for h in [1, 2, 3, 7, 9, 11, 13, 15, 17]:
        amp = 0.26 / (1.0 + 0.18 * abs(h - 11))
        carrier += amp * np.sin(2.0 * np.pi * (h * f0) * t)
    return (carrier * syl_gate * 0.42).astype(np.float64)


def _synth_heavy_brass_chorus(t: np.ndarray, pivot_sec: float = 3.428) -> np.ndarray:
    """Synthesize abrupt fortissimo brass section entering at chorus pivot with formant collision."""
    gate = np.where(t >= pivot_sec, 1.0 - np.exp(-np.maximum(0.0, t - pivot_sec) * 40.0), 0.0)
    horn = np.zeros_like(t)
    for freq, weight in [(440.0, 0.22), (880.0, 0.20), (1760.0, 0.30), (2420.0, 0.34), (2860.0, 0.28), (3740.0, 0.24)]:
        horn += weight * np.sin(2.0 * np.pi * freq * t + 0.25)
    return (horn * gate * 0.55).astype(np.float64)


def generate_demo_4stems(blueprint: SongBlueprint, total_bars: int = 8) -> Dict[str, np.ndarray]:
    """Build 4 realistic 48 kHz studio stems with sparse verse -> heavy brass chorus pivot."""
    bar_n = blueprint.bar_duration_samples()
    n_samples = total_bars * bar_n
    t = np.arange(n_samples, dtype=np.float64) / float(blueprint.sample_rate)
    pivot_sec = (2 * bar_n) / float(blueprint.sample_rate)
    return {
        "BASS": _synth_walking_bass_and_kick(t, blueprint.bpm),
        "MID": _synth_rhodes_and_snaps(t, blueprint.bpm),
        "VOCAL": _synth_contralto_vocal_formants(t, blueprint.bpm),
        "BRASS": _synth_heavy_brass_chorus(t, pivot_sec=pivot_sec),
    }


def _run_rtl_parity_if_available(repo_root: Path | None) -> Dict[str, Any]:
    """Run live Icarus Verilog parity test against frozen jedi_kagome_reducer_768d.v if present."""
    if repo_root is None or not (repo_root / "rtl_v6" / "jedi_kagome_reducer_768d.v").is_file():
        return {"executed": False, "reason": "rtl_v6 directory not attached"}
    rng = np.random.RandomState(380300)
    u = rng.randn(768)
    u /= np.linalg.norm(u)
    r = u * 0.985 + 0.03 * rng.randn(768)
    r /= np.linalg.norm(r)
    res = verify_rtl_reducer_parity(repo_root, u, r, mask12=0xFFF)
    res_voc = verify_rtl_reducer_parity(repo_root, u, r, mask12=0x1C0)
    return {"executed": True, "master_12tile": res, "bus3_vocal_3tile": res_voc}


def run_full_audio_v3_benchmark(out_dir: Path, repo_root: Path | None = None) -> Dict[str, Any]:
    """Execute complete VL-0..VL-4 audio pipeline, write 24-bit WAVs, and emit JSON receipt."""
    t0 = time.perf_counter()
    out_dir.mkdir(parents=True, exist_ok=True)
    bp = SongBlueprint(title="The Blissfully Unaware (FALCON Audio V3.0 Studio Master)", bpm=140.0)
    hal = FalconV7VirtualHal(frame_ms=10.6667)
    stems = generate_demo_4stems(bp, total_bars=8)

    raw_crush = np.clip(stems["BASS"] + stems["MID"] + stems["VOCAL"] + stems["BRASS"], -0.99, 0.99)
    crush_sha = write_wav(out_dir / "01_legacy_single_bus_brass_crush.wav", raw_crush, bp.sample_rate, bits=24)

    sanctuary = FourBusCrossoverSanctuary(sample_rate=bp.sample_rate)
    master_pcm, sanc_rec = sanctuary.mix_4stems_with_sanctuary(hal, stems, gains=bp.bus_gains)
    master_sha = write_wav(out_dir / "02_falcon_audio_v3_sanctuary_master.wav", master_pcm, bp.sample_rate, bits=24)

    apll = ApllLyricGrid(bp.lyrics_syllables, bpm=bp.bpm)
    transients = extract_drum_transients(stems["BASS"], bp.sample_rate)
    eos_26s = apll.check_eos_proposal(completed_syllables=3, t_sec=26.0)
    slot0 = apll.evaluate_vocal_slot(hal, 0, 0.02, apll.slots[0].ref_vec_192d)

    arranger = AcogArranger(bp)
    acog_bars = arranger.audit_bars_acog(hal, master_pcm)
    _, seam_info = arranger.bridge_chunk_seam_on_barline(master_pcm, master_pcm)

    eco = SurgicalBarEcoEngine(bp)
    bar_n = bp.bar_duration_samples()
    t_patch = np.arange(2 * bar_n, dtype=np.float64) / float(bp.sample_rate)
    soft_horn = 0.72 * _synth_heavy_brass_chorus(t_patch, pivot_sec=0.0)
    eco_stems, eco_rec = eco.apply_bar_eco(hal, stems, "BRASS", 5, 6, soft_horn)
    eco_master, _ = sanctuary.mix_4stems_with_sanctuary(hal, eco_stems, gains=bp.bus_gains)
    eco_sha = write_wav(out_dir / "03_falcon_audio_v3_post_2bar_eco.wav", eco_master, bp.sample_rate, bits=24)

    elapsed_s = time.perf_counter() - t0
    song_dur_s = master_pcm.shape[0] / float(bp.sample_rate)
    report = {
        "package": "pqms_falcon_audio",
        "version": "3.0.0",
        "frozen_falcon_v702_paper_sha256": FROZEN_FALCON_V702_PAPER_SHA256,
        "frozen_modeb_spine_gds_sha256": FROZEN_MODEB_SPINE_GDS_SHA256,
        "audio_duration_sec": round(song_dur_s, 4),
        "wall_processing_sec": round(elapsed_s, 4),
        "realtime_speedup_x": round(song_dur_s / max(1e-6, elapsed_s), 2),
        "wav_artifacts": {
            "legacy_single_bus_crush_wav_sha256": crush_sha,
            "falcon_v3_sanctuary_master_wav_sha256": master_sha,
            "falcon_v3_post_2bar_eco_wav_sha256": eco_sha,
            "sanctuary_master_metrics": measure_audio_metrics(master_pcm),
        },
        "vl0_hal_utilization": hal.utilization_report(sanc_rec.frames_processed),
        "vl1_apll_and_eos_guard": {
            "detected_drum_transients_count": len(transients),
            "slot0_check": slot0,
            "premature_26s_eos_guard": eos_26s,
        },
        "vl2_crossover_vocal_sanctuary": sanc_rec.__dict__,
        "vl3_acog_and_bar_seam_bridge": {"bars_audited": len(acog_bars), "seam_bridge": seam_info},
        "vl4_surgical_bar_eco": eco_rec.__dict__,
        "rtl_iverilog_q230_parity": _run_rtl_parity_if_available(repo_root),
    }
    (out_dir / "VMAX_AUDIO_V3_BENCHMARK_REPORT.json").write_text(
        json.dumps(report, indent=2) + "\n",
        encoding="utf-8",
    )
    return report
