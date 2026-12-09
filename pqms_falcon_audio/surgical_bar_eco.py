"""
pqms_falcon_audio/surgical_bar_eco.py

VL-4: Surgical In-Place Bar-ECO Engine & Open-Source AI Co-Producer Plugin Adapters.
Transfers the FALCON V7.0.2 Surgical In-Place-ECO Law (> 99.5% frozen backbone, FIRM
placement, local dirty_nets micro-cut) directly to multitrack music production:
- Freezes 100% of non-target bars and non-target stem buses (bit-identical PCM!)
- Patches only dirty_bars = [start_bar..end_bar] on the selected bus with raised-cosine
  boundary phase welding and VL-0 Q2.30 RCF continuity verification (auto-rollback into
  quarantine buffer if seam coherence fails).
- Provides open-source plugin adapters for local Demucs 4-stem separation and local
  MusicGen / Stable Audio Open stem-patch hooks (zero cloud lock-in).

Every function McCabe CC <= 5, 0 semicolons, 0 tabs.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess
from typing import Callable, Dict, Optional, Tuple

import numpy as np

from pqms_falcon_audio.acog_arranger import SongBlueprint, _bar_feature_768d
from pqms_falcon_audio.crossover_sanctuary import FourBusCrossoverSanctuary
from pqms_falcon_audio.falcon_v7_hal import BUS_MASKS, FalconV7VirtualHal
from pqms_falcon_audio.wav_io import read_wav


@dataclass(frozen=True)
class BarEcoReceipt:
    """Audit receipt for a surgical in-place multitrack bar patch."""

    target_bus: str
    hardware_tile_mask: str
    start_bar: int
    end_bar: int
    frozen_backbone_ratio: float
    untouched_samples_bit_identical: bool
    seam_rcf_q230: float
    committed: bool
    quarantine_triggered: bool
    status: str


def _weld_segment_in_place(
    orig: np.ndarray,
    patch: np.ndarray,
    i0: int,
    i1: int,
    fade_n: int,
) -> np.ndarray:
    """Splice patch into orig[i0:i1] with raised-cosine micro-fades leaving outside samples bit-exact."""
    out = orig.copy()
    seg_len = i1 - i0
    fit = np.zeros(seg_len, dtype=np.float64)
    copy_n = min(seg_len, patch.shape[0])
    fit[:copy_n] = patch[:copy_n]
    fn = min(fade_n, seg_len // 4)
    w = 0.5 * (1.0 - np.cos(np.linspace(0.0, np.pi, fn)))
    fit[:fn] = orig[i0 : i0 + fn] * (1.0 - w) + fit[:fn] * w
    fit[-fn:] = fit[-fn:] * (1.0 - w) + orig[i1 - fn : i1] * w
    out[i0:i1] = fit
    return out


def _outside_bit_identical(orig: np.ndarray, patched: np.ndarray, i0: int, i1: int) -> bool:
    """Check exact bitwise equality of all samples outside the [i0:i1] dirty bar cut."""
    left_eq = bool(np.array_equal(orig[:i0], patched[:i0]))
    right_eq = bool(np.array_equal(orig[i1:], patched[i1:]))
    return left_eq & right_eq


def _replace_single_bus(stems: Dict[str, np.ndarray], bus_key: str, patched_bus: np.ndarray) -> Dict[str, np.ndarray]:
    """Return cloned stems dictionary replacing only bus_key."""
    out: Dict[str, np.ndarray] = {}
    for k, v in stems.items():
        out[k] = patched_bus if k == bus_key else v.copy()
    return out


class SurgicalBarEcoEngine:
    """VL-4 Virtual Studio Layer: patches dirty_bars in-place without re-rolling the song."""

    def __init__(self, blueprint: SongBlueprint, min_seam_rcf: float = 0.75) -> None:
        self.blueprint = blueprint
        self.min_seam_rcf = float(min_seam_rcf)
        self.quarantine_tio_log: list[Dict[str, object]] = []

    def apply_bar_eco(
        self,
        hal: FalconV7VirtualHal,
        stems: Dict[str, np.ndarray],
        target_bus: str,
        start_bar: int,
        end_bar: int,
        replacement_pcm: np.ndarray,
    ) -> Tuple[Dict[str, np.ndarray], BarEcoReceipt]:
        """Patch target_bus across 1-indexed [start_bar..end_bar] while freezing all else FIRM."""
        bus_key = target_bus.upper()
        mask_name = {
            "BASS": "BUS_1_BASS_TIME",
            "MID": "BUS_2_HARMONIC_MID",
            "VOCAL": "BUS_3_VOCAL_SANCTUARY",
            "BRASS": "BUS_4_BRASS_LEAD",
        }[bus_key]
        orig = np.asarray(stems[bus_key], dtype=np.float64)
        bar_n = self.blueprint.bar_duration_samples()
        i0 = max(0, (int(start_bar) - 1) * bar_n)
        i1 = min(orig.shape[0], int(end_bar) * bar_n)
        fade_n = max(32, int(round(0.010 * self.blueprint.sample_rate)))
        patched_bus = _weld_segment_in_place(orig, np.asarray(replacement_pcm, dtype=np.float64), i0, i1, fade_n)
        ref_feat = _bar_feature_768d(orig[max(0, i0 - bar_n) : max(bar_n, i0)])
        new_feat = _bar_feature_768d(patched_bus[i0:i1])
        rcf_val = hal.evaluate_768d(new_feat, ref_feat).rcf_float
        return self._finalize_eco(stems, bus_key, mask_name, orig, patched_bus, start_bar, end_bar, i0, i1, rcf_val)

    def _finalize_eco(
        self,
        stems: Dict[str, np.ndarray],
        bus_key: str,
        mask_name: str,
        orig: np.ndarray,
        patched_bus: np.ndarray,
        start_bar: int,
        end_bar: int,
        i0: int,
        i1: int,
        rcf_val: float,
    ) -> Tuple[Dict[str, np.ndarray], BarEcoReceipt]:
        """Commit valid surgical patch or rollback cleanly via T_I/O quarantine."""
        total_samples = int(stems["BASS"].shape[0] + stems["MID"].shape[0] + stems["VOCAL"].shape[0] + stems["BRASS"].shape[0])
        frozen_ratio = 1.0 - (float(max(0, i1 - i0)) / float(max(1, total_samples)))
        outside_exact = _outside_bit_identical(orig, patched_bus, i0, i1)
        if rcf_val < self.min_seam_rcf:
            self.quarantine_tio_log.append({"bus": bus_key, "bars": (start_bar, end_bar), "rcf": rcf_val})
            return dict(stems), BarEcoReceipt(
                target_bus=bus_key,
                hardware_tile_mask=f"0x{BUS_MASKS[mask_name]:03X}",
                start_bar=start_bar,
                end_bar=end_bar,
                frozen_backbone_ratio=round(frozen_ratio, 6),
                untouched_samples_bit_identical=True,
                seam_rcf_q230=round(rcf_val, 6),
                committed=False,
                quarantine_triggered=True,
                status="QUARANTINED_TIO_ROLLBACK_FIRM_INTACT",
            )
        return _replace_single_bus(stems, bus_key, patched_bus), BarEcoReceipt(
            target_bus=bus_key,
            hardware_tile_mask=f"0x{BUS_MASKS[mask_name]:03X}",
            start_bar=start_bar,
            end_bar=end_bar,
            frozen_backbone_ratio=round(frozen_ratio, 6),
            untouched_samples_bit_identical=outside_exact,
            seam_rcf_q230=round(rcf_val, 6),
            committed=True,
            quarantine_triggered=False,
            status="SURGICAL_BAR_ECO_COMMITTED",
        )


class OpenSourceAiStemAdapter:
    """Zero-lock-in adapter for Demucs 4-stem separation and local AI patch callbacks."""

    def __init__(self, sample_rate: int = 48000, local_patch_fn: Optional[Callable[[str, float], np.ndarray]] = None) -> None:
        self.sample_rate = int(sample_rate)
        self.local_patch_fn = local_patch_fn

    def separate_wav_to_4buses(self, wav_path: str | Path, work_dir: Optional[Path] = None) -> Tuple[Dict[str, np.ndarray], str]:
        """Use local Demucs CLI if installed; otherwise fall back transparently to VL-2 LR4 4-bus splitter."""
        demucs_bin = shutil.which("demucs")
        if demucs_bin and work_dir is not None:
            return self._run_demucs_cli(demucs_bin, Path(wav_path), work_dir)
        pcm, sr = read_wav(wav_path)
        splitter = FourBusCrossoverSanctuary(sample_rate=sr)
        return splitter.split_stereo_or_mono_to_4buses(pcm), "VL2_LR4_ZERO_PHASE_FALLBACK"

    def _run_demucs_cli(self, demucs_bin: str, wav_path: Path, work_dir: Path) -> Tuple[Dict[str, np.ndarray], str]:
        """Invoke open-source Demucs htdemucs 4-stem separator locally and map to BUS 1..4."""
        subprocess.run([demucs_bin, "-n", "htdemucs", "-o", str(work_dir), str(wav_path)], check=True)
        stem_dir = work_dir / "htdemucs" / wav_path.stem
        drums, _ = read_wav(stem_dir / "drums.wav")
        bass, _ = read_wav(stem_dir / "bass.wav")
        other, _ = read_wav(stem_dir / "other.wav")
        vocals, sr = read_wav(stem_dir / "vocals.wav")
        splitter = FourBusCrossoverSanctuary(sample_rate=sr)
        other_split = splitter.split_stereo_or_mono_to_4buses(other)
        return {
            "BASS": np.mean(drums + bass, axis=1) if drums.ndim == 2 else (drums + bass),
            "MID": other_split["BASS"] + other_split["MID"],
            "VOCAL": np.mean(vocals, axis=1) if vocals.ndim == 2 else vocals,
            "BRASS": other_split["VOCAL"] + other_split["BRASS"],
        }, "DEMUCS_HTDEMUCS_4STEM"
