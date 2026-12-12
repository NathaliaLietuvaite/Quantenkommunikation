#!/usr/bin/env python3
"""
pqms_node_alpha_v2/launch_via_chip_ctl.py

Sovereign launcher executing `pqms_node_alpha_v2.node_alpha_v2_pipeline` strictly
through `/home/nathalia/chip_node_alpha_v2.sh` (`/home/nathalia/chip_ctl.sh`).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import time

STATE_FILE = Path("/home/nathalia/vmax_workspace/synth_state/node_alpha_v2_runner/controller_state.json")
LOG_FILE = Path("/tmp/worm_v3_logs/node_alpha_v2_chip_ctl.log")
CTL_SCRIPT = "/home/nathalia/chip_node_alpha_v2.sh"


def _clean_stale_pid() -> None:
    """Ensure executable LF wrapper script and clear dead PID from `controller_state.json`."""
    ctl_p = Path(CTL_SCRIPT)
    ctl_p.write_text(ctl_p.read_text(encoding="utf-8").replace("\r\n", "\n"), encoding="utf-8")
    os.chmod(ctl_p, 0o755)
    if not STATE_FILE.is_file():
        return
    data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    pid = int(data.get("pid") or 0)
    if pid <= 0:
        STATE_FILE.unlink()
        return
    try:
        os.kill(pid, 0)
    except OSError:
        STATE_FILE.unlink()


def main() -> int:
    """Start Node Alpha V2 verification pipeline via `chip_ctl.sh` and wait cleanly."""
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    _clean_stale_pid()
    start_res = subprocess.run([CTL_SCRIPT, "start"], capture_output=True, text=True)
    print(start_res.stdout.strip())

    while True:
        time.sleep(2.0)
        stat_res = subprocess.run([CTL_SCRIPT, "status"], capture_output=True, text=True)
        out = stat_res.stdout.strip()
        if "Zustand: RUNNING" not in out:
            print(out)
            break

    if LOG_FILE.is_file():
        tail = "\n".join(LOG_FILE.read_text(encoding="utf-8", errors="ignore").splitlines()[-35:])
        print("--- LOG TAIL ---")
        print(tail)
        return 0 if "Zustand: COMPLETED" in out else 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
