"""
pqms_falcon_audio/cli.py

Command-line interface (`python3 -m pqms_falcon_audio` / `falcon-audio`) for
PQMS-ODOS-MTSC-AUDIO-V3.0:
  - demo       : Run full 4-stem 48 kHz / 24-bit WAV benchmark & emit SHA-256 report
  - mix        : Mix 4 input WAV stems through VL-2 Vocal Sanctuary using a YAML blueprint
  - eco        : Execute VL-4 Surgical In-Place Bar-ECO on a specific stem bus & bar range
  - console    : Launch local 4-Bus Studio Mixing Console in browser (127.0.0.1:8730)

Every function McCabe CC <= 5, 0 semicolons, 0 tabs.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Optional

from pqms_falcon_audio.acog_arranger import SongBlueprint
from pqms_falcon_audio.crossover_sanctuary import FourBusCrossoverSanctuary
from pqms_falcon_audio.falcon_v7_hal import FalconV7VirtualHal
from pqms_falcon_audio.studio_synth_bench import run_full_audio_v3_benchmark
from pqms_falcon_audio.surgical_bar_eco import SurgicalBarEcoEngine
from pqms_falcon_audio.wav_io import read_wav, write_wav
from pqms_falcon_audio.web_console import serve_studio_console


def _build_parser() -> argparse.ArgumentParser:
    """Construct CLI parser for falcon-audio."""
    p = argparse.ArgumentParser(prog="falcon-audio", description="PQMS FALCON Audio V3.0 Virtual Studio Console")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("demo", help="Run 48 kHz 24-bit WAV multitrack benchmark & RTL Q2.30 check")
    d.add_argument("--out-dir", default="/tmp/falcon_audio_v3_demo", help="Output folder for WAVs and JSON report")
    d.add_argument("--repo-root", default="", help="Optional repo root for iverilog RTL parity check")

    m = sub.add_parser("mix", help="Mix 4 WAV stems with VL-2 Gram-Schmidt Vocal Sanctuary")
    m.add_argument("--blueprint", required=True, help="Path to YAML/JSON SongBlueprint")
    m.add_argument("--bass", required=True)
    m.add_argument("--mid", required=True)
    m.add_argument("--vocal", required=True)
    m.add_argument("--brass", required=True)
    m.add_argument("--out", required=True)

    e = sub.add_parser("eco", help="Apply VL-4 Surgical In-Place Bar-ECO to one stem WAV")
    e.add_argument("--blueprint", required=True)
    e.add_argument("--bus", required=True, choices=["BASS", "MID", "VOCAL", "BRASS"])
    e.add_argument("--stem-wav", required=True)
    e.add_argument("--patch-wav", required=True)
    e.add_argument("--start-bar", type=int, required=True)
    e.add_argument("--end-bar", type=int, required=True)
    e.add_argument("--out", required=True)

    c = sub.add_parser("console", help="Launch 4-Bus Studio Mixing Console web UI")
    c.add_argument("--host", default="127.0.0.1")
    c.add_argument("--port", type=int, default=8730)
    return p


def _cmd_mix(args: argparse.Namespace) -> int:
    """Execute 4-stem WAV Vocal Sanctuary mix."""
    bp = SongBlueprint.from_file(args.blueprint)
    stems = {
        "BASS": read_wav(args.bass)[0],
        "MID": read_wav(args.mid)[0],
        "VOCAL": read_wav(args.vocal)[0],
        "BRASS": read_wav(args.brass)[0],
    }
    hal = FalconV7VirtualHal()
    sanc = FourBusCrossoverSanctuary(sample_rate=bp.sample_rate)
    pcm, rec = sanc.mix_4stems_with_sanctuary(hal, stems, gains=bp.bus_gains)
    sha = write_wav(args.out, pcm, bp.sample_rate, bits=24)
    print(json.dumps({"out_wav": args.out, "sha256": sha, "sanctuary": rec.__dict__}, indent=2))
    return 0


def _cmd_eco(args: argparse.Namespace) -> int:
    """Execute single-stem surgical bar patch."""
    bp = SongBlueprint.from_file(args.blueprint)
    stem_pcm, sr = read_wav(args.stem_wav)
    patch_pcm, _ = read_wav(args.patch_wav)
    mono_s = stem_pcm[:, 0] if stem_pcm.ndim == 2 else stem_pcm
    mono_p = patch_pcm[:, 0] if patch_pcm.ndim == 2 else patch_pcm
    stems = {k: mono_s for k in ["BASS", "MID", "VOCAL", "BRASS"]}
    hal = FalconV7VirtualHal()
    eco = SurgicalBarEcoEngine(bp)
    patched, rec = eco.apply_bar_eco(hal, stems, args.bus, args.start_bar, args.end_bar, mono_p)
    sha = write_wav(args.out, patched[args.bus], sr, bits=24)
    print(json.dumps({"out_wav": args.out, "sha256": sha, "eco_receipt": rec.__dict__}, indent=2))
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    """Entry point for falcon-audio CLI."""
    args = _build_parser().parse_args(argv)
    if args.cmd == "demo":
        rroot = Path(args.repo_root) if args.repo_root else None
        rep = run_full_audio_v3_benchmark(Path(args.out_dir), repo_root=rroot)
        print(json.dumps(rep, indent=2))
        return 0
    if args.cmd == "mix":
        return _cmd_mix(args)
    if args.cmd == "eco":
        return _cmd_eco(args)
    serve_studio_console(host=args.host, port=args.port)
    return 0
