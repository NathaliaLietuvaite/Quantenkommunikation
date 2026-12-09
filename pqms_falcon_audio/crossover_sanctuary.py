"""
pqms_falcon_audio/crossover_sanctuary.py

VL-2: 4-Bus Zero-Phase Linkwitz-Riley (24 dB/oct, Braun LS 150 / NAD 3020e)
Dividing Network & Two-Pass Kahan-Parlett Complex STFT Gram-Schmidt Vocal Sanctuary.

Maps 384 active musical STFT bins (bins 15..399 @ 48 kHz, 351 Hz..9.35 kHz) 1:1 onto
the C^384 -> S^767 2-Pass Complex Born-Fidelity mode of the frozen FALCON V7.0.2
jedi_kagome_reducer_768d.v hardware. Every function McCabe CC <= 5, 0 semicolons.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

import numpy as np
from scipy import signal

from pqms_falcon_audio.falcon_v7_hal import BUS_MASKS, FalconV7VirtualHal

N_FFT = 2048
N_OVERLAP = 1536
STFT_BIN_LO = 15
STFT_BIN_HI = 399


@dataclass(frozen=True)
class SanctuaryMixReceipt:
    """Measured telemetry from a real 4-Bus STFT crossover & Vocal Sanctuary pass."""

    frames_processed: int
    vocal_active_frames: int
    pre_bleed_ratio_mean: float
    post_bleed_ratio_mean: float
    bleed_reduction_db: float
    brass_energy_retained_pct: float
    q230_post_born_fidelity_max: float
    bus_tile_masks: Dict[str, str]


def build_lr4_crossover_masks(freqs_hz: np.ndarray) -> Dict[str, np.ndarray]:
    """Construct exact amplitude-complementary zero-phase 24 dB/oct 4-bus masks (sum == 1.0)."""
    f4 = np.power(np.maximum(freqs_hz, 0.0), 4.0)
    lp_250 = (250.0**4) / (f4 + (250.0**4))
    lp_1500 = (1500.0**4) / (f4 + (1500.0**4))
    lp_4500 = (4500.0**4) / (f4 + (4500.0**4))
    return {
        "BASS": lp_250,
        "MID": np.maximum(0.0, lp_1500 - lp_250),
        "VOCAL": np.maximum(0.0, lp_4500 - lp_1500),
        "BRASS": np.maximum(0.0, 1.0 - lp_4500),
    }


def _two_pass_complex_gs(vec_b: np.ndarray, vec_v: np.ndarray) -> np.ndarray:
    """Two-Pass Kahan-Parlett complex Gram-Schmidt stripping of vec_v from vec_b."""
    v_norm_sq = float(np.real(np.vdot(vec_v, vec_v)))
    if v_norm_sq <= 1e-18:
        return vec_b.copy()
    alpha1 = np.vdot(vec_v, vec_b) / v_norm_sq
    b_pass1 = vec_b - alpha1 * vec_v
    alpha2 = np.vdot(vec_v, b_pass1) / v_norm_sq
    return b_pass1 - alpha2 * vec_v


def _subband_formant_orthogonalize(brass_slice: np.ndarray, vocal_slice: np.ndarray) -> np.ndarray:
    """Apply Two-Pass Gram-Schmidt across 16-bin formant sub-bands + global 384-bin check."""
    out = brass_slice.copy()
    for start in range(0, 384, 16):
        end = start + 16
        out[start:end] = _two_pass_complex_gs(out[start:end], vocal_slice[start:end])
    return _two_pass_complex_gs(out, vocal_slice)


def _normalize_complex_384(vec_c: np.ndarray) -> np.ndarray:
    """Normalize 384-bin complex vector to unit L2 norm on S^767."""
    norm = float(np.sqrt(np.real(np.vdot(vec_c, vec_c))))
    return vec_c / norm if norm > 1e-15 else np.zeros(384, dtype=np.complex128)


def _prepare_mono_stem(raw: np.ndarray, n_len: int, gain: float, muted: bool) -> np.ndarray:
    """Trim stem to n_len, fold to mono if needed, and apply bus fader / mute."""
    eff_gain = 0.0 if muted else float(gain)
    mono = np.mean(raw[:n_len], axis=1) if raw.ndim == 2 else raw[:n_len]
    return mono * eff_gain


def _build_sanctuary_receipt(
    n_frames: int,
    pre_list: list[float],
    post_list: list[float],
    q30_max: float,
    e_in: float,
    e_out: float,
) -> SanctuaryMixReceipt:
    """Summarize frame-wise Vocal Sanctuary metrics into an immutable receipt."""
    if not pre_list:
        return SanctuaryMixReceipt(
            frames_processed=n_frames,
            vocal_active_frames=0,
            pre_bleed_ratio_mean=0.0,
            post_bleed_ratio_mean=0.0,
            bleed_reduction_db=0.0,
            brass_energy_retained_pct=100.0,
            q230_post_born_fidelity_max=0.0,
            bus_tile_masks={k: f"0x{v:03X}" for k, v in BUS_MASKS.items()},
        )
    pre_m = float(np.mean(pre_list))
    post_m = float(np.mean(post_list))
    red_db = float(10.0 * np.log10((pre_m + 1e-18) / (post_m + 1e-18)))
    return SanctuaryMixReceipt(
        frames_processed=n_frames,
        vocal_active_frames=len(pre_list),
        pre_bleed_ratio_mean=round(pre_m, 8),
        post_bleed_ratio_mean=round(post_m, 12),
        bleed_reduction_db=round(red_db, 2),
        brass_energy_retained_pct=round(100.0 * (e_out / e_in), 2),
        q230_post_born_fidelity_max=round(q30_max, 9),
        bus_tile_masks={k: f"0x{v:03X}" for k, v in BUS_MASKS.items()},
    )


class FourBusCrossoverSanctuary:
    """VL-2 Virtual Studio Layer: 4-Bus Braun-LS-150 dividing network & Vocal Sanctuary."""

    def __init__(self, sample_rate: int = 48000) -> None:
        self.sample_rate = int(sample_rate)

    def split_stereo_or_mono_to_4buses(self, mix_pcm: np.ndarray) -> Dict[str, np.ndarray]:
        """Split a single PCM track into 4 exact phase-coherent stems summing to 100% unity."""
        mono = np.mean(mix_pcm, axis=1) if mix_pcm.ndim == 2 else np.asarray(mix_pcm, dtype=np.float64)
        freqs, _, zxx = signal.stft(mono, fs=self.sample_rate, window="hann", nperseg=N_FFT, noverlap=N_OVERLAP)
        masks = build_lr4_crossover_masks(freqs)
        stems: Dict[str, np.ndarray] = {}
        for name, m_vec in masks.items():
            _, rec = signal.istft(zxx * m_vec[:, np.newaxis], fs=self.sample_rate, window="hann", nperseg=N_FFT, noverlap=N_OVERLAP)
            stems[name] = rec[: mono.size].astype(np.float64)
        return stems

    def mix_4stems_with_sanctuary(
        self,
        hal: FalconV7VirtualHal,
        stems: Dict[str, np.ndarray],
        gains: Dict[str, float] | None = None,
        mutes: Dict[str, bool] | None = None,
    ) -> Tuple[np.ndarray, SanctuaryMixReceipt]:
        """Mix 4 stems while enforcing complex Gram-Schmidt Vocal Sanctuary on BUS 4 vs. BUS 3."""
        g_map = gains if gains is not None else {"BASS": 1.0, "MID": 1.0, "VOCAL": 1.0, "BRASS": 1.0}
        m_map = mutes if mutes is not None else {}
        keys = ("BASS", "MID", "VOCAL", "BRASS")
        n_len = min(stems["BASS"].shape[0], stems["MID"].shape[0], stems["VOCAL"].shape[0], stems["BRASS"].shape[0])
        s_clean: Dict[str, np.ndarray] = {}
        for k in keys:
            s_clean[k] = _prepare_mono_stem(stems[k], n_len, g_map.get(k, 1.0), m_map.get(k, False))
        _, _, z_voc = signal.stft(s_clean["VOCAL"], fs=self.sample_rate, window="hann", nperseg=N_FFT, noverlap=N_OVERLAP)
        _, _, z_brs = signal.stft(s_clean["BRASS"], fs=self.sample_rate, window="hann", nperseg=N_FFT, noverlap=N_OVERLAP)
        z_brs_ortho, receipt = self._orthogonalize_stft_frames(hal, z_voc, z_brs)
        _, brs_rec = signal.istft(z_brs_ortho, fs=self.sample_rate, window="hann", nperseg=N_FFT, noverlap=N_OVERLAP)
        master = s_clean["BASS"] + s_clean["MID"] + s_clean["VOCAL"] + brs_rec[:n_len]
        peak = float(np.max(np.abs(master)))
        master_safe = (master / (peak * 1.02)) if peak > 0.98 else master
        return master_safe.astype(np.float64), receipt

    def _orthogonalize_stft_frames(
        self,
        hal: FalconV7VirtualHal,
        z_voc: np.ndarray,
        z_brs: np.ndarray,
    ) -> Tuple[np.ndarray, SanctuaryMixReceipt]:
        """Frame-by-frame C^384 Vocal Sanctuary orthogonalization and Q2.30 Born-Fidelity audit."""
        z_out = z_brs.copy()
        n_frames = int(z_voc.shape[1])
        pre_list: list[float] = []
        post_list: list[float] = []
        q30_max = 0.0
        e_in = 1e-18
        e_out = 1e-18
        for f_idx in range(n_frames):
            v_sl = z_voc[STFT_BIN_LO:STFT_BIN_HI, f_idx]
            b_sl = z_brs[STFT_BIN_LO:STFT_BIN_HI, f_idx]
            v_en = float(np.real(np.vdot(v_sl, v_sl)))
            b_en = float(np.real(np.vdot(b_sl, b_sl)))
            if min(v_en, b_en) > 1e-9:
                v_u = _normalize_complex_384(v_sl)
                b_u = _normalize_complex_384(b_sl)
                pre_list.append(float(np.abs(np.vdot(v_u, b_u)) ** 2))
                b_perp = _subband_formant_orthogonalize(b_sl, v_sl)
                z_out[STFT_BIN_LO:STFT_BIN_HI, f_idx] = b_perp
                bp_u = _normalize_complex_384(b_perp)
                post_list.append(float(np.abs(np.vdot(v_u, bp_u)) ** 2))
                _, fid_f = hal.evaluate_complex_stft_384c(bp_u, v_u)
                q30_max = max(q30_max, fid_f)
                e_in += b_en
                e_out += float(np.real(np.vdot(b_perp, b_perp)))
        return z_out, _build_sanctuary_receipt(n_frames, pre_list, post_list, q30_max, e_in, e_out)
