"""
pqms_falcon_audio/acog_arranger.py

VL-3: Deterministic SongBlueprint Arranger, Anti-Collapse ODOS Gate (ACOG, SRM <= 0.98),
0.0s Zero-Intro Hardware Shunt, and Bar-Aligned Geodesic Seam Bridge across 37.2s
(2048-Token @ 55 Hz) context walls. Every function McCabe CC <= 5, 0 semicolons.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
import yaml

from pqms_falcon_audio.falcon_v7_hal import FalconV7VirtualHal

ACOG_SRM_CEILING = 0.98


@dataclass
class SongBlueprint:
    """Declarative studio song sheet replacing conversational LLM prompt buffers."""

    title: str = "Untitled Sovereign Track"
    bpm: float = 140.0
    beats_per_bar: int = 4
    sample_rate: int = 48000
    mode: str = "STUDIO_PRECISION"
    no_intro_shunt: bool = True
    lyrics_syllables: List[str] = field(default_factory=lambda: ["You", "walk", "in", "to", "my", "cir", "cle", "now"])
    sections: List[Dict[str, Any]] = field(
        default_factory=lambda: [
            {"name": "VERSE_SPARSE", "start_bar": 1, "end_bar": 10},
            {"name": "CHORUS_HEAVY_BRASS", "start_bar": 11, "end_bar": 18},
            {"name": "SOLO_BREAK", "start_bar": 19, "end_bar": 24},
        ]
    )
    bus_gains: Dict[str, float] = field(
        default_factory=lambda: {"BASS": 1.0, "MID": 0.95, "VOCAL": 1.05, "BRASS": 1.0}
    )

    @classmethod
    def from_file(cls, path: str | Path) -> "SongBlueprint":
        """Load SongBlueprint from YAML or JSON studio sheet."""
        p = Path(path)
        raw = p.read_text(encoding="utf-8")
        data = json.loads(raw) if p.suffix.lower() == ".json" else yaml.safe_load(raw)
        return cls(**data)

    def bar_duration_samples(self) -> int:
        """Exact PCM sample count per musical bar."""
        bar_sec = (60.0 / float(self.bpm)) * float(self.beats_per_bar)
        return int(round(bar_sec * float(self.sample_rate)))


def _bar_feature_768d(bar_pcm: np.ndarray) -> np.ndarray:
    """Extract normalized 768D log-magnitude + spectral envelope embedding of one musical bar."""
    mono = np.mean(bar_pcm, axis=1) if bar_pcm.ndim == 2 else np.asarray(bar_pcm, dtype=np.float64)
    spec = np.abs(np.fft.rfft(mono, n=2048))[:768]
    feat = np.log1p(spec)
    norm = float(np.linalg.norm(feat))
    return (feat / norm) if norm > 1e-12 else np.zeros(768, dtype=np.float64)


def _find_first_vocal_bar(voc: np.ndarray, bar_n: int, thresh: float) -> int:
    """Locate 0-based index of first bar exceeding vocal RMS onset threshold."""
    mono_v = np.mean(voc, axis=1) if voc.ndim == 2 else voc
    n_bars = max(1, mono_v.size // bar_n)
    for b_idx in range(n_bars):
        rms = float(np.sqrt(np.mean(mono_v[b_idx * bar_n : (b_idx + 1) * bar_n] ** 2)))
        if rms >= thresh:
            return b_idx
    return 0


class AcogArranger:
    """VL-3 Virtual Studio Layer: enforces 0.0s Downbeat Shunt, ACOG Loop-Veto, and Bar Seam Bridge."""

    def __init__(self, blueprint: SongBlueprint, window_bars: int = 4) -> None:
        self.blueprint = blueprint
        self.window_bars = int(window_bars)
        self.bar_history: List[np.ndarray] = []
        self.loop_veto_bars: List[int] = []

    def apply_zero_intro_shunt(self, stems: Dict[str, np.ndarray], vocal_onset_thresh: float = 0.015) -> Tuple[Dict[str, np.ndarray], Dict[str, Any]]:
        """Eliminate forced 18-20s instrumental intro padding cleanly on Bar 1 Beat 1 (t=0.0s)."""
        if not self.blueprint.no_intro_shunt:
            return stems, {"shunt_applied": False, "trimmed_seconds": 0.0}
        bar_n = self.blueprint.bar_duration_samples()
        first_bar = _find_first_vocal_bar(stems["VOCAL"], bar_n, vocal_onset_thresh)
        cut = first_bar * bar_n
        trimmed = {k: v[cut:] for k, v in stems.items()}
        return trimmed, {
            "shunt_applied": cut > 0,
            "trimmed_bars": first_bar,
            "trimmed_seconds": round(cut / float(self.blueprint.sample_rate), 3),
        }

    def audit_bars_acog(self, hal: FalconV7VirtualHal, master_pcm: np.ndarray) -> List[Dict[str, Any]]:
        """Evaluate normalized Structural Repetition Metric SRM(t) across bars via VL-0 Q2.30 HAL."""
        self.bar_history.clear()
        self.loop_veto_bars.clear()
        bar_n = self.blueprint.bar_duration_samples()
        n_bars = max(1, master_pcm.shape[0] // bar_n)
        report: List[Dict[str, Any]] = []
        for b_idx in range(n_bars):
            seg = master_pcm[b_idx * bar_n : (b_idx + 1) * bar_n]
            feat = _bar_feature_768d(seg)
            srm = self._compute_bar_srm(hal, feat)
            veto = len(self.bar_history) >= 2 and srm > ACOG_SRM_CEILING
            if veto:
                self.loop_veto_bars.append(b_idx + 1)
            else:
                self.bar_history.append(feat)
            report.append({"bar": b_idx + 1, "srm_q230": round(srm, 6), "acog_loop_veto": veto})
        return report

    def _compute_bar_srm(self, hal: FalconV7VirtualHal, feat_768: np.ndarray) -> float:
        """Compute mean Q2.30 squared inner product against recent W bar embeddings."""
        if not self.bar_history:
            return 0.0
        recent = self.bar_history[-self.window_bars :]
        sims = [hal.evaluate_768d(feat_768, past).rcf_float for past in recent]
        return float(np.mean(sims))

    def bridge_chunk_seam_on_barline(
        self,
        chunk_a_pcm: np.ndarray,
        chunk_b_pcm: np.ndarray,
        crossfade_ms: float = 25.0,
    ) -> Tuple[np.ndarray, Dict[str, Any]]:
        """Snap 37.2s (2048-token) chunk seam strictly to the last full barline with equal-power bridge."""
        bar_n = self.blueprint.bar_duration_samples()
        full_bars_a = max(1, chunk_a_pcm.shape[0] // bar_n)
        snap_len = full_bars_a * bar_n
        xf_n = min(bar_n // 4, max(32, int(round((crossfade_ms / 1000.0) * self.blueprint.sample_rate))))
        a_trim = chunk_a_pcm[:snap_len].astype(np.float64)
        b_in = chunk_b_pcm.astype(np.float64)
        theta = np.linspace(0.0, 0.5 * np.pi, xf_n)
        fade_out = np.cos(theta)
        fade_in = np.sin(theta)
        overlap = a_trim[-xf_n:] * fade_out + b_in[:xf_n] * fade_in
        joined = np.concatenate([a_trim[:-xf_n], overlap, b_in[xf_n:]], axis=0)
        return joined, {
            "snapped_bar_index": full_bars_a,
            "seam_time_sec": round(snap_len / float(self.blueprint.sample_rate), 4),
            "crossfade_samples": xf_n,
        }
