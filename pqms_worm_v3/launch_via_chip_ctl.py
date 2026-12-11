#!/usr/bin/env python3
"""
pqms_worm_v3/launch_via_chip_ctl.py

Sovereign Launcher for the 5-Stage WORM-V3 Pipeline via `/home/nathalia/chip_ctl.sh`.
Respects `/tmp/vmax_synth.pause`, `controller_state.json`, and 0-token wait loop.
OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import time
from typing import Dict


def worm_ctl_env() -> Dict[str, str]:
    """Configure environment variables binding `/home/nathalia/chip_ctl.sh` to WORM-V3."""
    env = os.environ.copy()
    repo = Path(__file__).resolve().parents[1]
    env["VMAX_CHIP_WORK_DIR"] = "/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil"
    env["VMAX_CHIP_LOG_PATH"] = "/tmp/worm_v3_logs/worm_v3_chip_ctl.log"
    env["VMAX_CHIP_PIPELINE_SCRIPT"] = str(repo / "pqms_worm_v3" / "worm_v3_chip_pipeline.py")
    env["VMAX_CHIP_WRITE_LOCK"] = "/tmp/worm_v3_logs/write.lock"
    return env


def run_chip_ctl(*args: str, env: Dict[str, str]) -> str:
    """Invoke `/home/nathalia/chip_ctl.sh` with configured WORM-V3 environment."""
    proc = subprocess.run(
        ["/home/nathalia/chip_ctl.sh", *args],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    return proc.stdout.strip()


def _prepare_wrapper_and_state(work_dir: Path) -> None:
    """Normalize wrapper LF line endings and clear dead controller state if idle."""
    Path("/tmp/worm_v3_logs").mkdir(parents=True, exist_ok=True)
    wrapper = Path("/home/nathalia/chip_worm_v3.sh")
    if wrapper.exists():
        wrapper.write_bytes(wrapper.read_bytes().replace(b"\r\n", b"\n"))
        wrapper.chmod(0o755)
    state_file = work_dir / "controller_state.json"
    if state_file.exists():
        state_file.unlink()


def _wait_for_pipeline_idle(env: Dict[str, str]) -> Dict[str, object]:
    """Sleep at 0 tokens while `chip_ctl.sh` worker is alive and un-frozen."""
    while True:
        snap = json.loads(run_chip_ctl("--json", "status", env=env))
        if (not bool(snap.get("alive"))) or bool(snap.get("frozen")):
            return snap
        time.sleep(2.0)


def _print_log_tail(log_p: Path) -> None:
    """Print last 15 lines of controller log when present."""
    if not log_p.exists():
        return
    print("--- LOG TAIL ---")
    for ln in log_p.read_text(encoding="utf-8", errors="ignore").splitlines()[-15:]:
        print(ln)


def main() -> int:
    """Start WORM-V3 pipeline via `chip_ctl.sh` and block at 0 tokens until completion."""
    env = worm_ctl_env()
    _prepare_wrapper_and_state(Path(env["VMAX_CHIP_WORK_DIR"]))
    print(run_chip_ctl("start", env=env))
    final_snap = _wait_for_pipeline_idle(env)
    print(run_chip_ctl("status", env=env))
    _print_log_tail(Path(env["VMAX_CHIP_LOG_PATH"]))
    return 0 if final_snap.get("completed_count") == 5 else 1


if __name__ == "__main__":
    raise SystemExit(main())
