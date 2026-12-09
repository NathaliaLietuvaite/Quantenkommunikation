"""
pqms_falcon_audio/wav_io.py

Zero-cloud-dependency 16-bit and 24-bit PCM .wav I/O and studio signal metrics
(RMS dBFS, True Peak dBFS, SHA-256 provenance). All functions McCabe CC <= 5.
"""

from __future__ import annotations

import hashlib
import wave
from pathlib import Path
from typing import Dict, Tuple

import numpy as np


def _decode_pcm16(raw: bytes, channels: int) -> np.ndarray:
    """Decode 16-bit little-endian signed PCM bytes to float64 in [-1.0, 1.0]."""
    arr = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    return arr.reshape(-1, channels)


def _decode_pcm24(raw: bytes, channels: int) -> np.ndarray:
    """Decode 24-bit little-endian signed PCM bytes to float64 in [-1.0, 1.0]."""
    u8 = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3)
    val = (
        u8[:, 0].astype(np.int32)
        | (u8[:, 1].astype(np.int32) << 8)
        | (u8[:, 2].astype(np.int32) << 16)
    )
    signed = np.where(val & 0x800000, val - 0x1000000, val)
    arr = signed.astype(np.float64) / 8388608.0
    return arr.reshape(-1, channels)


def read_wav(path: str | Path) -> Tuple[np.ndarray, int]:
    """Read 16-bit or 24-bit PCM WAV file into shape (N, C) float64 array and sample_rate."""
    p = Path(path)
    with wave.open(str(p), "rb") as wf:
        channels = wf.getnchannels()
        sr = wf.getframerate()
        width = wf.getsampwidth()
        raw = wf.readframes(wf.getnframes())
    if width == 2:
        return _decode_pcm16(raw, channels), sr
    if width == 3:
        return _decode_pcm24(raw, channels), sr
    raise ValueError(f"Unsupported WAV sample width: {width} bytes")


def _encode_pcm24(samples_2d: np.ndarray) -> bytes:
    """Encode clipped float64 array in [-1.0, 1.0) to 24-bit signed little-endian PCM."""
    clipped = np.clip(samples_2d, -1.0, 0.99999988)
    scaled = np.rint(clipped * 8388608.0).astype(np.int32)
    u24 = np.where(scaled < 0, scaled + 0x1000000, scaled).astype(np.uint32)
    flat = u24.reshape(-1)
    out = np.empty((flat.size, 3), dtype=np.uint8)
    out[:, 0] = flat & 0xFF
    out[:, 1] = (flat >> 8) & 0xFF
    out[:, 2] = (flat >> 16) & 0xFF
    return out.tobytes()


def write_wav(path: str | Path, samples: np.ndarray, sample_rate: int = 48000, bits: int = 24) -> str:
    """Write float64 audio (N,) or (N, C) to 16-bit or 24-bit WAV and return SHA-256 hex."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    arr = samples[:, np.newaxis] if samples.ndim == 1 else samples
    width = 3 if bits == 24 else 2
    if width == 3:
        payload = _encode_pcm24(arr)
    else:
        clipped = np.clip(arr, -1.0, 0.999969)
        payload = np.rint(clipped * 32768.0).astype("<i2").tobytes()
    with wave.open(str(p), "wb") as wf:
        wf.setnchannels(int(arr.shape[1]))
        wf.setsampwidth(width)
        wf.setframerate(int(sample_rate))
        wf.writeframes(payload)
    return hashlib.sha256(p.read_bytes()).hexdigest()


def measure_audio_metrics(samples: np.ndarray) -> Dict[str, float]:
    """Compute studio RMS dBFS, Peak dBFS, and Crest Factor dB on float64 audio."""
    flat = np.asarray(samples, dtype=np.float64).reshape(-1)
    rms = float(np.sqrt(np.mean(flat * flat)) + 1e-15)
    peak = float(np.max(np.abs(flat)) + 1e-15)
    rms_db = float(20.0 * np.log10(rms))
    peak_db = float(20.0 * np.log10(peak))
    return {
        "rms_dbfs": round(rms_db, 3),
        "peak_dbfs": round(peak_db, 3),
        "crest_db": round(peak_db - rms_db, 3),
    }
