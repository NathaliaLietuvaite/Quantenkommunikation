"""
pqms_falcon_audio/web_console.py

Local 4-Bus Virtual Silicon Studio Mixing Console HTTP server (default 127.0.0.1:8730).
Zero external cloud or CDN dependencies. Gives musicians real channel faders, hardware
tile-mask readouts (0x007/0x038/0x1C0/0xE00), 24-bit WAV rendering, and Surgical Bar-ECO
instead of an apologetic chatbot window. Every function McCabe CC <= 5, 0 semicolons.
"""

from __future__ import annotations

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import tempfile
from typing import Any, Dict

import numpy as np

from pqms_falcon_audio.acog_arranger import SongBlueprint
from pqms_falcon_audio.crossover_sanctuary import FourBusCrossoverSanctuary
from pqms_falcon_audio.falcon_v7_hal import FalconV7VirtualHal
from pqms_falcon_audio.studio_synth_bench import generate_demo_4stems
from pqms_falcon_audio.surgical_bar_eco import SurgicalBarEcoEngine
from pqms_falcon_audio.wav_io import measure_audio_metrics, write_wav


class StudioConsoleState:
    """In-memory multitrack session state backing the 4-bus browser mixing desk."""

    def __init__(self, work_dir: Path) -> None:
        self.work_dir = work_dir
        self.work_dir.mkdir(parents=True, exist_ok=True)
        self.blueprint = SongBlueprint(title="Interactive FALCON Audio V3 Session", bpm=140.0)
        self.stems = generate_demo_4stems(self.blueprint, total_bars=8)
        self.latest_wav = self.work_dir / "console_master.wav"
        self.render_mix({"gains": self.blueprint.bus_gains, "mutes": {}})

    def render_mix(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Render 4-bus Gram-Schmidt Vocal Sanctuary master to 24-bit WAV."""
        hal = FalconV7VirtualHal(frame_ms=10.6667)
        sanc = FourBusCrossoverSanctuary(sample_rate=self.blueprint.sample_rate)
        gains = params.get("gains", self.blueprint.bus_gains)
        mutes = params.get("mutes", {})
        pcm, rec = sanc.mix_4stems_with_sanctuary(hal, self.stems, gains=gains, mutes=mutes)
        sha = write_wav(self.latest_wav, pcm, self.blueprint.sample_rate, bits=24)
        return {
            "mode": params.get("mode", "STUDIO_PRECISION"),
            "wav_sha256": sha,
            "audio_metrics": measure_audio_metrics(pcm),
            "vocal_sanctuary": rec.__dict__,
            "hal_utilization": hal.utilization_report(rec.frames_processed),
        }

    def apply_eco(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Apply surgical in-place bar ECO on one stem bus and re-render master."""
        hal = FalconV7VirtualHal(frame_ms=10.6667)
        eco = SurgicalBarEcoEngine(self.blueprint)
        bus = str(params.get("target_bus", "BRASS")).upper()
        b0 = int(params.get("start_bar", 5))
        b1 = int(params.get("end_bar", 6))
        scale = float(params.get("scale", 0.70))
        bar_n = self.blueprint.bar_duration_samples()
        i0 = max(0, (b0 - 1) * bar_n)
        i1 = min(self.stems[bus].shape[0], b1 * bar_n)
        patch = self.stems[bus][i0:i1] * scale
        self.stems, rec = eco.apply_bar_eco(hal, self.stems, bus, b0, b1, patch)
        mix_info = self.render_mix({"gains": self.blueprint.bus_gains, "mutes": {}})
        return {"bar_eco_receipt": rec.__dict__, "updated_master_sha256": mix_info["wav_sha256"]}


def _make_handler(state: StudioConsoleState):
    """Create bound HTTP request handler class for the local mixing desk."""
    html_bytes = (Path(__file__).resolve().parent / "assets" / "console.html").read_bytes()

    class ConsoleHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt: str, *args: object) -> None:
            return None

        def _send_bytes(self, code: int, ctype: str, data: bytes) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self) -> None:
            if self.path.startswith("/api/audio.wav"):
                self._send_bytes(200, "audio/wav", state.latest_wav.read_bytes())
                return
            self._send_bytes(200, "text/html; charset=utf-8", html_bytes)

        def do_POST(self) -> None:
            n_len = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(n_len).decode("utf-8")) if n_len > 0 else {}
            res = state.apply_eco(body) if self.path == "/api/eco" else state.render_mix(body)
            self._send_bytes(200, "application/json", json.dumps(res).encode("utf-8"))

    return ConsoleHandler


def serve_studio_console(host: str = "127.0.0.1", port: int = 8730, work_dir: Path | None = None) -> None:
    """Launch local 4-Bus Virtual Silicon Studio Console at http://host:port."""
    wdir = work_dir or Path(tempfile.mkdtemp(prefix="falcon_audio_v3_"))
    state = StudioConsoleState(wdir)
    srv = HTTPServer((host, int(port)), _make_handler(state))
    print(f"[FALCON-AUDIO-V3] 4-Bus Studio Console active at http://{host}:{port}")
    srv.serve_forever()
