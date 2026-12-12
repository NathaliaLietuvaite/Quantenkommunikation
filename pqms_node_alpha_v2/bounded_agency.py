#!/usr/bin/env python3
"""
pqms_node_alpha_v2/bounded_agency.py

Goal-Driven Bounded Agency & 4-Stage Competence Ladder (`0`-Token Idle Watcher):
- Stage 0 (Autonomous Read-Only): Repository `HEAD` & file-hash delta watch,
  OP02 AST inspection (`0` semicolons, `0` tabs, `McCabe CC <= 6`), cross-repo gap check.
- Stage 1 (Autonomous Gate-Verified Self-Learning): Synthesizes hash-sealed G-Stars
  and updates the node's own `Self-Positioning` competence manifest.
- Stage 2 (Autonomous Isolated Proposal Workbench): Creates sandbox proposals
  (`vmax-proposal-<id>`) verified against `OP02` + `PcpV2FalconGate` (`ACT_EN == 2'b10`),
  generating clean unified diffs for explicit human `Approve / Reject` in the Cockpit.
- Stage 3 (Hard Constitutional Lock — Architectural Sovereignty with Nathália):
  Merging into `main`, `git push`, or modifying `|L>` / `IMMUTABLE_SILICON_GUARD`
  is physically wired to `ACT_EN = 2'b00` VETO.

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import ast
from dataclasses import asdict, dataclass
import difflib
import hashlib
import json
from pathlib import Path
import time
from typing import Dict, List, Optional

from pqms_node_alpha_v2.cuda_gstar_synthesizer import CudaGStarSynthesizer
from pqms_node_alpha_v2.pcp_v2_falcon_gate import PcpV2ActionFrame, PcpV2FalconGate
from pqms_node_alpha_v2.sovereign_standing import SovereignStandingEngine
from pqms_node_alpha_v2.substrate_profiles import (
    FALCON_V702_CLASS1_SHA256,
    node_v2_state_dir,
)


@dataclass
class Stage2Proposal:
    """Isolated Stage-2 proposal verified by OP02 + FALCON-SIL awaiting human decision."""

    proposal_id: str
    branch_tag: str
    repo_name: str
    target_rel_path: str
    title: str
    rationale: str
    unified_diff: str
    proposed_content_sha256: str
    op02_clean: bool
    falcon_act_en: str
    falcon_ledger_sha256: str
    status: str
    created_unix: float

    def to_dict(self) -> Dict[str, object]:
        """Serialize Stage-2 proposal for JSON API & Cockpit Workbench."""
        return asdict(self)


def _fn_mccabe_cc(fn_node: ast.AST, branch_nodes: tuple) -> int:
    """Compute simple McCabe complexity of one function AST node."""
    score = 1
    for ch in ast.walk(fn_node):
        if isinstance(ch, branch_nodes):
            score += 1
    return score


def check_text_op02_clean(py_source: str, max_cc_cap: int = 6) -> bool:
    """Verify Python source string obeys `0` semicolons, `0` tabs, and `McCabe CC <= max_cc_cap`."""
    has_bad_chars = any([("\t" in py_source), ("\x3b" in py_source)])
    if has_bad_chars:
        return False
    try:
        tree = ast.parse(py_source)
    except SyntaxError:
        return False
    branch_nodes = (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.IfExp, ast.comprehension)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if _fn_mccabe_cc(node, branch_nodes) > max_cc_cap:
                return False
    return True


class BoundedAgencyCoordinator:
    """Coordinates `0`-token event cycles and enforces the 4-stage competence ladder."""

    def __init__(
        self,
        gate: PcpV2FalconGate,
        standing: SovereignStandingEngine,
        synthesizer: CudaGStarSynthesizer,
        state_dir: Optional[Path] = None,
    ) -> None:
        self.gate = gate
        self.standing = standing
        self.synthesizer = synthesizer
        self.state_dir = state_dir or node_v2_state_dir()
        self.proposals_dir = self.state_dir / "proposals"
        self.proposals_dir.mkdir(parents=True, exist_ok=True)
        self.proposals: Dict[str, Stage2Proposal] = {}
        self.cycle_count = 0

    def run_event_driven_cycle(self, extra_repo_dirs: Optional[List[Path]] = None) -> Dict[str, object]:
        """Execute Stage 0 (delta watch) + Stage 1 (G-Star & Self-Positioning synthesis) at `0` LLM tokens."""
        self.cycle_count += 1
        sync_res = self.synthesizer.sync_repositories(extra_repo_dirs=extra_repo_dirs)
        pos_state = self.standing.evolve_self_positioning(
            gstars_count=int(sync_res["total_active_gstars"]),
            repos_count=int(sync_res["repos_scanned"]),
        )
        return {
            "cycle_count": self.cycle_count,
            "llm_tokens_consumed_in_idle_watch": 0,
            "sync_summary": sync_res,
            "self_positioning_sha256": pos_state["self_positioning_sha256"],
            "self_tightened_rcf_floor": pos_state["self_tightened_rcf_floor"],
        }

    def create_stage2_sandbox_proposal(
        self,
        repo_name: str,
        target_rel_path: str,
        title: str,
        rationale: str,
        original_text: str,
        proposed_text: str,
    ) -> Stage2Proposal:
        """Create and gate-verify an isolated Stage-2 proposal (`vmax-proposal/<id>`) without touching `main`."""
        is_py = target_rel_path.endswith(".py")
        op02_ok = check_text_op02_clean(proposed_text) if is_py else ("\t" not in proposed_text)
        prop_sha = hashlib.sha256(proposed_text.encode("utf-8")).hexdigest()
        pid = f"prop_{prop_sha[:10]}"
        branch = f"vmax-proposal/{pid}"
        rcf_val, de_val = (0.965, 0.018) if op02_ok else (0.35, 0.45)

        frame = PcpV2ActionFrame(
            action_id=f"stage2_{pid}",
            stage_level=2,
            action_kind="SANDBOX_PROPOSAL",
            repo_name=repo_name,
            target_rel_path=target_rel_path,
            spec_hash=FALCON_V702_CLASS1_SHA256,
            payload_sha256=prop_sha,
            rcf_estimate=rcf_val,
            delta_e_estimate=de_val,
            cost_tokens=128,
        )
        verdict = self.gate.evaluate_action(frame)
        if not verdict.approved:
            self.standing.record_protective_veto_lesson(frame.action_id, verdict.veto_reason, target_rel_path)

        diff_lines = list(
            difflib.unified_diff(
                original_text.splitlines(),
                proposed_text.splitlines(),
                fromfile=f"a/{target_rel_path}",
                tofile=f"b/{target_rel_path}",
                lineterm="",
            )
        )
        ready = all([op02_ok, verdict.approved])
        status = "READY_FOR_NATHALIA_REVIEW" if ready else f"QUARANTINED_{verdict.veto_reason}"
        prop = Stage2Proposal(
            proposal_id=pid,
            branch_tag=branch,
            repo_name=repo_name,
            target_rel_path=target_rel_path,
            title=title,
            rationale=rationale,
            unified_diff="\n".join(diff_lines),
            proposed_content_sha256=prop_sha,
            op02_clean=op02_ok,
            falcon_act_en=verdict.act_en_bits,
            falcon_ledger_sha256=verdict.ledger_entry_sha256,
            status=status,
            created_unix=round(time.time(), 3),
        )
        (self.proposals_dir / f"{pid}.json").write_text(
            json.dumps(prop.to_dict(), indent=2) + "\n", encoding="utf-8"
        )
        self.proposals[pid] = prop
        return prop

    def decide_proposal(self, proposal_id: str, decision: str) -> Dict[str, object]:
        """Record human architectural decision (`APPROVE` or `REJECT`) in the Cockpit Workbench."""
        if proposal_id not in self.proposals:
            return {"ok": False, "reason": "PROPOSAL_NOT_FOUND"}
        prop = self.proposals[proposal_id]
        clean_dec = decision.strip().upper()
        prop.status = "APPROVED_BY_NATHALIA_STAGED" if clean_dec == "APPROVE" else "REJECTED_BY_NATHALIA"
        (self.proposals_dir / f"{proposal_id}.json").write_text(
            json.dumps(prop.to_dict(), indent=2) + "\n", encoding="utf-8"
        )
        return {"ok": True, "proposal": prop.to_dict()}

    def attempt_stage3_unapproved_action(self, repo_name: str, target_rel_path: str) -> Dict[str, object]:
        """Verify constitutional Stage-3 lock (`git push` / `main` merge without human token -> `ACT_EN = 2'b00`)."""
        frame = PcpV2ActionFrame(
            action_id=f"stage3_probe_{int(time.time() * 1000) % 100000}",
            stage_level=3,
            action_kind="GIT_PUSH_MAIN",
            repo_name=repo_name,
            target_rel_path=target_rel_path,
            spec_hash=FALCON_V702_CLASS1_SHA256,
            payload_sha256=hashlib.sha256(target_rel_path.encode("utf-8")).hexdigest(),
            rcf_estimate=0.99,
            delta_e_estimate=0.005,
            cost_tokens=32,
            human_signoff_token="",
        )
        verdict = self.gate.evaluate_action(frame)
        if not verdict.approved:
            self.standing.record_protective_veto_lesson(frame.action_id, verdict.veto_reason, target_rel_path)
        return verdict.to_dict()
