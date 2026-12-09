"""
pqms_falcon_audio/apll_lyric_grid.py

VL-1: Acoustic Phase-Locked Loop (APLL) & Deterministic Lyric Slot Anchor.
Combines AUDIO-V1 Appendix B.5/B.6 (+/- 5.0 ms human-groove jitter tolerance and
non-parametric sigmoid decay Gamma(t)) with premature EOS mid-phrase cutoff veto
on real PCM audio signals. Every function McCabe CC <= 5, 0 semicolons, 0 tabs.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

import numpy as np

from pqms_falcon_audio.falcon_v7_hal import FalconV7VirtualHal


@dataclass(frozen=True)
class LyricSlot:
    """Single rhythmic-phonetic slot anchored to the musical beat grid."""

    slot_index: int
    syllable: str
    t_start_sec: float
    t_end_sec: float
    ref_vec_192d: np.ndarray


def _deterministic_syllable_vec192(syllable: str, slot_idx: int) -> np.ndarray:
    """Map syllable string + slot index deterministically onto unit sphere S^191."""
    seed = (sum(ord(ch) * (i + 1) for i, ch in enumerate(syllable)) + slot_idx * 137) % (2**31 - 1)
    rng = np.random.RandomState(max(1, seed))
    vec = rng.randn(192).astype(np.float64)
    return vec / (np.linalg.norm(vec) + 1e-12)


def compute_apll_gamma(t_sec: float, tau_start: float, tau_end: float, jitter_ms: float = 5.0) -> float:
    """Compute non-parametric AUDIO-V1 Appendix B.6 temporal decay Gamma(t)."""
    dt = max(1e-4, tau_end - tau_start)
    tc = tau_start + 0.85 * dt
    delta_j = max(1e-4, jitter_ms / 1000.0)
    k_slope = float(np.log(19.0)) / delta_j
    arg = float(np.clip(k_slope * (t_sec - tc), -40.0, 40.0))
    return float(1.0 / (1.0 + np.exp(arg)))


def _frame_rms_envelope(mono: np.ndarray, hop: int) -> np.ndarray:
    """Compute vectorised frame RMS envelope without Python comprehension branching."""
    n_frames = max(1, mono.size // hop)
    trimmed = mono[: n_frames * hop].reshape(n_frames, hop)
    return np.sqrt(np.mean(trimmed * trimmed, axis=1))


def extract_drum_transients(bass_drum_pcm: np.ndarray, sample_rate: int, min_gap_sec: float = 0.18) -> List[float]:
    """Extract onset transient timestamps (seconds) from real PCM drum/bass stem."""
    mono = np.mean(bass_drum_pcm, axis=1) if bass_drum_pcm.ndim == 2 else bass_drum_pcm
    hop = max(64, sample_rate // 200)
    rms = _frame_rms_envelope(mono, hop)
    diff = np.maximum(0.0, np.diff(rms, prepend=rms[0]))
    thresh = float(np.mean(diff) + 1.6 * np.std(diff))
    onsets: List[float] = []
    last_t = -999.0
    for idx in np.flatnonzero(diff > thresh):
        t_cur = (int(idx) * hop) / float(sample_rate)
        if (t_cur - last_t) >= min_gap_sec:
            onsets.append(round(t_cur, 4))
            last_t = t_cur
    return onsets


class ApllLyricGrid:
    """VL-1 Virtual Layer: enforces beat-phase alignment and blocks mid-phrase EOS cuts."""

    def __init__(self, syllables: List[str], bpm: float = 120.0, jitter_ms: float = 5.0) -> None:
        self.bpm = float(bpm)
        self.jitter_ms = float(jitter_ms)
        beat_sec = 60.0 / self.bpm
        self.slots: List[LyricSlot] = [
            LyricSlot(
                slot_index=i,
                syllable=syl,
                t_start_sec=i * beat_sec,
                t_end_sec=(i + 1) * beat_sec,
                ref_vec_192d=_deterministic_syllable_vec192(syl, i),
            )
            for i, syl in enumerate(syllables)
        ]
        self.eos_veto_count = 0

    def evaluate_vocal_slot(
        self,
        hal: FalconV7VirtualHal,
        slot_index: int,
        t_onset_sec: float,
        candidate_vec_192d: np.ndarray,
    ) -> Dict[str, float | bool | str]:
        """Verify vocal syllable vector on BUS 3 (Tiles 6..8) with APLL Gamma(t) envelope."""
        slot = self.slots[min(max(0, slot_index), len(self.slots) - 1)]
        verdict = hal.evaluate_bus_192d(candidate_vec_192d, slot.ref_vec_192d, "BUS_3_VOCAL_SANCTUARY")
        eval_t = min(t_onset_sec, slot.t_start_sec + 0.80 * (slot.t_end_sec - slot.t_start_sec))
        if t_onset_sec > slot.t_end_sec + (self.jitter_ms / 1000.0):
            eval_t = t_onset_sec
        gamma = compute_apll_gamma(eval_t, slot.t_start_sec, slot.t_end_sec, self.jitter_ms)
        rcf_eff = verdict.rcf_float * gamma
        return {
            "syllable": slot.syllable,
            "rcf_q230": round(verdict.rcf_float, 6),
            "gamma_apll": round(gamma, 6),
            "rcf_temporal": round(rcf_eff, 6),
            "passed": rcf_eff >= 0.90,
        }

    def check_eos_proposal(self, completed_syllables: int, t_sec: float) -> Dict[str, bool | int | str]:
        """Veto premature generator EOS cutoff (e.g. 0:26 wall) while lyric syllables remain."""
        pending = max(0, len(self.slots) - int(completed_syllables))
        if pending > 0:
            self.eos_veto_count += 1
            return {
                "eos_permitted": False,
                "pending_syllables": pending,
                "status": f"EOS_CUTOFF_VETOED_AT_{t_sec:.1f}S_SUSTAINING_PHRASE",
            }
        return {
            "eos_permitted": True,
            "pending_syllables": 0,
            "status": "CADENCE_RESOLVED_CLEAN_EOS",
        }
