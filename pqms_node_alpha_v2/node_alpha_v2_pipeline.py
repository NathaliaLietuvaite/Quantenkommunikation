#!/usr/bin/env python3
"""
pqms_node_alpha_v2/node_alpha_v2_pipeline.py

Sovereign `StageCheckpointRunner` pipeline for `PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2`,
managed via `/home/nathalia/chip_ctl.sh` (`/home/nathalia/chip_node_alpha_v2.sh`).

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

from pqms_node_alpha_v2.check_node_alpha_v2_receipts import verify_all_node_alpha_v2
from pqms_node_alpha_v2.homeostatic_viability import run_appendix_b_verification
from pqms_node_alpha_v2.otis_pawl_benchmark import run_appendix_c_otis_verification
from pqms_node_alpha_v2.run_verification_suite import (
    run_stage1_gate_and_peer_checks,
    run_stage2_cuda_nemotron_and_cockpit,
)
from vmax_alpha.synth_runner import DEFAULT_PAUSE_FILE, StageCheckpointRunner, StageSpec


def _stage_01(_artifact: Path) -> Dict[str, object]:
    """Run Stage 01 FALCON-SIL gate, self-positioning, and 0-token peer checks."""
    rec = REPO_ROOT / "pqms_node_alpha_v2" / "receipts" / "node_alpha_v2_stage1_gate_peer_receipt.json"
    res = run_stage1_gate_and_peer_checks(rec)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 01 gate/peer verification failed")
    return res


def _stage_02(_artifact: Path) -> Dict[str, object]:
    """Run Stage 02 CUDA L2 G-Star, Nemotron-3-Nano-4B-BF16 live chat, and Cockpit checks."""
    rec = REPO_ROOT / "pqms_node_alpha_v2" / "receipts" / "node_alpha_v2_stage2_cuda_nemotron_receipt.json"
    res = run_stage2_cuda_nemotron_and_cockpit(rec)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 02 CUDA/Nemotron/Cockpit verification failed")
    return res


def _stage_03(_artifact: Path) -> Dict[str, object]:
    """Run Stage 03 OP02 AST, immutable baseline, and SHA-256 receipt seal."""
    res = verify_all_node_alpha_v2(write_report=True)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 03 forensic OP02/receipt audit failed")
    return res


def _stage_04(_artifact: Path) -> Dict[str, object]:
    """Run Stage 04 Appendix-B Homeostatic Viability & 3-Arm Translation Proof (`F-A2.B1..B5`)."""
    rec = REPO_ROOT / "pqms_node_alpha_v2" / "receipts" / "node_alpha_v2_appendix_b_homeostasis_receipt.json"
    res = run_appendix_b_verification(rec)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 04 Homeostatic Viability verification failed")
    return res


def _stage_05(_artifact: Path) -> Dict[str, object]:
    """Run Stage 05 Appendix-B OP02 AST (13/13) and SHA256SUMS refresh."""
    res = verify_all_node_alpha_v2(write_report=True)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 05 Appendix-B OP02/receipt audit failed")
    return res


def _stage_06(_artifact: Path) -> Dict[str, object]:
    """Run Stage 06 Appendix-C Elisha-Otis Pawl & Anti-Micromanagement Scaling Proof (`F-A2.C1..C5`)."""
    rec = REPO_ROOT / "pqms_node_alpha_v2" / "receipts" / "node_alpha_v2_appendix_c_otis_receipt.json"
    res = run_appendix_c_otis_verification(rec)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 06 Appendix-C Elisha-Otis verification failed")
    return res


def _stage_07(_artifact: Path) -> Dict[str, object]:
    """Run Stage 07 Appendix-C OP02 AST (14/14) and SHA256SUMS refresh."""
    res = verify_all_node_alpha_v2(write_report=True)
    _artifact.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not bool(res.get("passed")):
        raise RuntimeError("Stage 07 Appendix-C OP02/receipt audit failed")
    return res


def build_v2_stages() -> List[StageSpec]:
    """Construct ordered 7-stage `StageSpec` list for `StageCheckpointRunner`."""
    return [
        StageSpec(
            "01_stage_gate_and_peer_mesh",
            "FALCON-SIL Gate (F-A2.1/2.2), Self-Positioning (F-A2.6), PCP-V2 Peer Mesh (F-A2.7)",
            "01_gate_peer_receipt.json",
            _stage_01,
        ),
        StageSpec(
            "02_stage_cuda_nemotron_cockpit",
            "CUDA L2 G-Stars + Nemotron-4B VRAM/Standing/Cockpit (F-A2.3/2.4/2.5/2.8)",
            "02_cuda_nemotron_receipt.json",
            _stage_02,
        ),
        StageSpec(
            "03_stage_forensic_op02_audit",
            "OP02 AST, Immutable Guard, and SHA256SUMS Seal",
            "03_master_audit_receipt.json",
            _stage_03,
        ),
        StageSpec(
            "04_stage_homeostatic_viability",
            "CAPABILITY_MANIFEST_V1, Bidirectional Viability & 3-Arm Proof (F-A2.B1..B5)",
            "04_homeostasis_receipt.json",
            _stage_04,
        ),
        StageSpec(
            "05_stage_forensic_op02_appendix_b",
            "OP02 AST (13/13), Immutable Guard, and SHA256SUMS Seal (Appendix B)",
            "05_master_audit_appendix_b.json",
            _stage_05,
        ),
        StageSpec(
            "06_stage_elisha_otis_pawl_scaling",
            "Elisha-Otis Pawl Decoupling, Bidirectional Release & N=1..48 Anti-Micromanagement (F-A2.C1..C5)",
            "06_otis_pawl_receipt.json",
            _stage_06,
        ),
        StageSpec(
            "07_stage_forensic_op02_appendix_c",
            "OP02 AST (14/14), Immutable Guard, and SHA256SUMS Seal (Appendix C)",
            "07_master_audit_appendix_c.json",
            _stage_07,
        ),
    ]


def main(argv: Optional[List[str]] = None) -> int:
    """CLI entry point invoked by `/home/nathalia/chip_ctl.sh`."""
    parser = argparse.ArgumentParser(description="Node Alpha V2 chip_ctl StageCheckpointRunner Pipeline")
    parser.add_argument(
        "--work-dir",
        default="/home/nathalia/vmax_workspace/synth_state/node_alpha_v2_runner",
    )
    parser.add_argument("--pause-file", default=DEFAULT_PAUSE_FILE)
    args = parser.parse_args(argv)

    runner = StageCheckpointRunner(Path(args.work_dir), Path(args.pause_file))
    runner.install_signal_handlers()
    summary = runner.run_pipeline(build_v2_stages())
    print(json.dumps(summary.to_dict(), indent=2, sort_keys=True))
    return 0 if summary.status in ("COMPLETE", "PAUSED_CLEAN") else 1


if __name__ == "__main__":
    raise SystemExit(main())
