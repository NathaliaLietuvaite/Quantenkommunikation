#!/usr/bin/env python3
"""
pqms_worm_v3/worm_v3_chip_pipeline.py

StageCheckpointRunner Multi-Stage Pipeline for PQMS-ODOS-MTSC-WORM-V3,
managed strictly via `/home/nathalia/chip_ctl.sh` (`V-MAX-12 Agent Order`):
- Stage `01_stage_c_formal`: SymbiYosys RTL proofs (`4/4`) + Lean 4 theorems (`5/5`)
- Stage `02_stage_a1_swarm`: Verilator-SIL build + 3-Arm ES (`N = 30`) Swarm Ablation
- Stage `03_stage_a2_citybrain`: Verilator-SIL `M = 4` (`48`-tile) City-Brain & SEU + `N = 32` Golden Vectors
- Stage `04_stage_b_gatelevel`: IHP SG13G2 `130 nm` Gate-Level `0-LSB` Spot-Check (`N = 32`)
- Stage `05_forensic_audit`: OP02-AST, Quota-Guard (`< 20 KB`), Immutable-Guard & `SHA256SUMS.txt`

Supports real-time user console control (`start`, `pause`, `pause --freeze`, `restart`, `status`).
OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from typing import Dict, List, Optional

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from pqms_worm_v3.check_worm_v3_receipts import verify_all_worm_v3
from pqms_worm_v3.run_stage_b_gatelevel import run_stage_b
from pqms_worm_v3.run_stage_c_formal import run_stage_c
from pqms_worm_v3.worm_v3_citybrain_ftb import run_citybrain_stress
from pqms_worm_v3.worm_v3_swarm_host import run_swarm_ablation
from vmax_alpha.synth_runner import DEFAULT_PAUSE_FILE, StageCheckpointRunner, StageSpec


def _stage_01_formal(_artifact: Path) -> Dict[str, object]:
    """Execute Stage C (SymbiYosys + Lean 4) or verify existing clean receipt."""
    out = REPO_ROOT / "pqms_worm_v3" / "receipts" / "worm_v3_stage_c_formal_receipt.json"
    res = run_stage_c(out)
    if not bool(res["all_passed"]):
        raise RuntimeError("Stage C Formal Verification failed!")
    return res


def _stage_02_swarm(_artifact: Path) -> Dict[str, object]:
    """Execute Stage A1 (Verilator-SIL + 3-Arm ES `N = 30` Swarm Ablation)."""
    out = REPO_ROOT / "pqms_worm_v3" / "receipts" / "worm_v3_stage_a1_swarm_receipt.json"
    res = run_swarm_ablation(out)
    if not bool(res["passed"]):
        raise RuntimeError("Stage A1 ES Swarm Ablation failed!")
    return res


def _stage_03_citybrain(_artifact: Path) -> Dict[str, object]:
    """Execute Stage A2 (`M = 4` City-Brain 4D-FTB + SEU Stress + `N = 32` Golden Vectors)."""
    out = REPO_ROOT / "pqms_worm_v3" / "receipts" / "worm_v3_stage_a2_citybrain_receipt.json"
    gold = Path("/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil/golden_vectors_n32.json")
    res = run_citybrain_stress(out, gold)
    if not bool(res["passed"]):
        raise RuntimeError("Stage A2 City-Brain 4D-FTB Stress failed!")
    return res


def _stage_04_gatelevel(_artifact: Path) -> Dict[str, object]:
    """Execute Stage B (IHP SG13G2 `130 nm` Gate-Level `0-LSB` Spot-Check on `N = 32` vectors)."""
    out = REPO_ROOT / "pqms_worm_v3" / "receipts" / "worm_v3_stage_b_gatelevel_receipt.json"
    gold = Path("/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil/golden_vectors_n32.json")
    res = run_stage_b(gold, out)
    if not bool(res["passed"]):
        raise RuntimeError("Stage B IHP SG13G2 Gate-Level 0-LSB Spot-Check failed!")
    return res


def _stage_05_audit(_artifact: Path) -> Dict[str, object]:
    """Execute final forensic receipt, OP02, Quota-Guard, and `SHA256SUMS.txt` audit."""
    res = verify_all_worm_v3(write_report=True)
    if not bool(res["passed"]):
        raise RuntimeError("Stage 05 Forensic Receipt Audit failed!")
    return res


def build_worm_v3_stages() -> List[StageSpec]:
    """Assemble ordered 5-stage WORM-V3 Proof-Carrying Silicon verification pipeline."""
    return [
        StageSpec("01_stage_c_formal", "SymbiYosys RTL + Compositional Lean 4 Proofs", "01_stage_c_formal.json", _stage_01_formal),
        StageSpec("02_stage_a1_swarm", "Verilator-SIL Build + 3-Arm ES N=30 Swarm Ablation", "02_stage_a1_swarm.json", _stage_02_swarm),
        StageSpec("03_stage_a2_citybrain", "M=4 Ganglion City-Brain 4D-FTB + SEU + N=32 Golden", "03_stage_a2_citybrain.json", _stage_03_citybrain),
        StageSpec("04_stage_b_gatelevel", "IHP SG13G2 130nm Gate-Level 0-LSB Parity Check", "04_stage_b_gatelevel.json", _stage_04_gatelevel),
        StageSpec("05_forensic_audit", "OP02 + Immutable-Guard + SHA256SUMS Seal", "05_forensic_audit.json", _stage_05_audit),
    ]


def main(argv: Optional[List[str]] = None) -> int:
    """CLI entry point invoked by `/home/nathalia/chip_ctl.sh`."""
    parser = argparse.ArgumentParser(description="WORM-V3 chip_ctl StageCheckpointRunner Pipeline")
    parser.add_argument(
        "--work-dir",
        default="/home/nathalia/vmax_workspace/synth_state/worm_v3_proof_sil",
    )
    parser.add_argument("--pause-file", default=DEFAULT_PAUSE_FILE)
    args = parser.parse_args(argv)

    runner = StageCheckpointRunner(Path(args.work_dir), Path(args.pause_file))
    runner.install_signal_handlers()
    summary = runner.run_pipeline(build_worm_v3_stages())
    print(json.dumps(summary.to_dict(), indent=2, sort_keys=True))
    return 0 if summary.status in ("COMPLETE", "PAUSED_CLEAN") else 1


if __name__ == "__main__":
    raise SystemExit(main())
