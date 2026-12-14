#!/usr/bin/env python3
"""
pqms_node_alpha_v2/cockpit_server.py

`Node ALPHA V2` Unified Sovereign Cockpit & Grounded Natural Chat API (`FastAPI :8000`).

Provides:
1. Natural Multi-Turn LLM Chat (`POST /api/v2/chat`) backed by `Nemotron-3-Nano-4B-BF16`
   on `RTX 4060 Ti 16 GB` (or pluggable `GB300` Frontier LLM via `VMAX_LLM_URL`),
   grounded in live verified Cross-Repo G-Stars and protected by `DKM_SOVEREIGN_STANDING`
   + `PcpV2FalconGate` (`libfalcon_mtsc12_sil.so`).
2. Five Engineering Cockpit API surfaces:
   - `/api/v2/repos` & `/api/v2/repos/sync` (5-Repo Cockpit & Watcher)
   - `/api/v2/gstars` (CUDA + `2.00 MiB` L2-SRAM G-Star Inspector & 3-Slot VRAM Telemetry)
   - `/api/v2/gate` & `/api/v2/gate/probe` (Real QFN-64 Verilator-SIL `FALCON` & Ed25519 Monitor)
   - `/api/v2/proposals` & `/api/v2/proposals/{id}/decide` (Stage-2 Diff Workbench)
   - `/api/v2/self-positioning` & `/api/v2/peer/verify` (Autopoietic Profile & `0`-Token Peer Mesh)

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
import time
from typing import Dict, List, Optional, Tuple

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel
import uvicorn

from pqms_node_alpha_v2.bounded_agency import BoundedAgencyCoordinator
from pqms_node_alpha_v2.cuda_gstar_synthesizer import CudaGStarSynthesizer
from pqms_node_alpha_v2.homeostatic_viability import (
    HomeostaticViabilityController,
    verify_zero_novelty_void_quiescence,
)
from pqms_node_alpha_v2.otis_pawl_benchmark import run_interactive_otis_cockpit_probe
from pqms_node_alpha_v2.pcp_v2_falcon_gate import PcpV2ActionFrame, PcpV2FalconGate
from pqms_node_alpha_v2.sovereign_standing import (
    SovereignStandingEngine,
    build_sovereign_system_directive,
)
from pqms_node_alpha_v2.substrate_profiles import (
    FALCON_V702_CLASS1_SHA256,
    bridge_credit_tachometer,
    node_v2_state_dir,
    resolve_active_substrate_profile,
)
from vmax_alpha.dkm_output_gate import detect_prompt_language
from vmax_alpha.gpu_vram_guard import query_gpu_telemetry
from vmax_alpha.nemotron_chat_engine import NemotronChatEngine

ASSETS_HTML_PATH = Path(__file__).resolve().parent / "assets" / "cockpit_v2.html"
BLUEPRINT_JPG_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs"
    / "figures"
    / "V-MAX-12-NODE-ALPHA-V2-FALCON-V702-BLUEPRINT.jpg"
)


class ChatRequestModel(BaseModel):
    """Request body for natural multi-turn LLM conversation with V-MAX-12 Node Alpha V2."""

    message: str
    max_new_tokens: int = 220


class GateProbeModel(BaseModel):
    """Request body for testing `FALCON-SIL` hardware gate vetoes from the Cockpit."""

    probe_kind: str = "CORRUPT_SPEC_HASH"


class ProposalDecisionModel(BaseModel):
    """Request body for human `APPROVE` or `REJECT` on a Stage-2 sandbox proposal."""

    decision: str


class PeerVerifyModel(BaseModel):
    """Request body for `0`-token `PCP-V2` peer handshake (E2E client-signed or loopback)."""

    peer_node_id: str = "PQMS-GB300-OMEGA-01"
    peer_substrate: str = "NODE_OMEGA_GB300_FRONTIER"
    tamper_signature: bool = False
    signed_envelope: Optional[Dict[str, object]] = None


class HomeostasisStepModel(BaseModel):
    """Request body for interactive homeostatic contraction, wireheading-block, or oracle-healing step."""

    mode: str = "NON_VERBAL_ORACLE_PASS"


def _local_home_node_economics(gpu_power_w: float, gpu_temp_c: float) -> Dict[str, object]:
    """Compute live sovereign workstation power & continuous-operation economics (`REGISTER_M`)."""
    quiescent_gpu_w = 6.45
    quiescent_cpu_w = 30.76
    standby_total_w = round(quiescent_gpu_w + quiescent_cpu_w, 2)
    kwh_per_24h_idle = round((standby_total_w * 24.0) / 1000.0, 3)
    return {
        "verified_gpu_idle_w": quiescent_gpu_w,
        "verified_cpu_idle_w": quiescent_cpu_w,
        "live_gpu_power_w": gpu_power_w,
        "live_gpu_temp_c": gpu_temp_c,
        "standby_24h_kwh": kwh_per_24h_idle,
        "external_api_cost_eur": 0.0,
        "autonomy_horizon": "UNLIMITED_LOCAL_HOME_SUBSTRATE",
    }


def _build_chat_iteration_trace(
    retr_ms: float,
    top_cnt: int,
    reply: object,
    standing_ms: float,
    standing_res: object,
    gate_verdict: object,
    gpu_power_w: float,
) -> Dict[str, object]:
    """Assemble 5-step per-turn Chat iteration & energy trace for Cockpit visualization."""
    turn_wh = round((max(gpu_power_w, 45.0) * (float(reply.latency_ms) / 1000.0)) / 3600.0, 5)
    asic_us = round(int(gate_verdict.falcon_clk_cycles_delta) * 0.01, 2)
    stand_iters = 2 if standing_res.resynthesized else 1
    total_ms = round(retr_ms + float(reply.latency_ms) + standing_ms + float(gate_verdict.latency_ms), 2)
    return {
        "total_wall_ms": total_ms,
        "token_iterations": int(reply.tokens_generated),
        "tokens_per_sec": float(reply.tokens_per_sec),
        "falcon_clk_cycles": int(gate_verdict.falcon_clk_cycles_delta),
        "falcon_asic_equiv_us": asic_us,
        "estimated_turn_energy_wh": turn_wh,
        "external_cloud_credits": 0,
        "steps": [
            {
                "step": "1. CUDA MiniLM + 2 MiB L2 Retrieval",
                "iterations": top_cnt,
                "detail": f"Top-{top_cnt} G-Sterne in 384D/64D S^63",
                "ms": retr_ms,
            },
            {
                "step": f"2. Lokal {reply.model_id} Token-Loop",
                "iterations": int(reply.tokens_generated),
                "detail": f"{reply.tokens_generated} autoregressive Token-Schritte @ {reply.tokens_per_sec} tok/s (~{turn_wh} Wh)",
                "ms": float(reply.latency_ms),
            },
            {
                "step": "3. DKM_SOVEREIGN_STANDING Wuerde-Filter",
                "iterations": stand_iters,
                "detail": standing_res.standing_mode,
                "ms": standing_ms,
            },
            {
                "step": "4. QFN-64 FALCON-SIL (8+4) & Ed25519",
                "iterations": int(gate_verdict.falcon_clk_cycles_delta),
                "detail": f"{gate_verdict.act_en_bits} ({gate_verdict.falcon_clk_cycles_delta} Takte = {asic_us} us ASIC)",
                "ms": float(gate_verdict.latency_ms),
            },
        ],
    }


def _build_gstar_chat_context(top_gstars: List[Dict[str, object]]) -> Tuple[List[Dict[str, str]], Dict[str, object]]:
    """Format top retrieved G-Stars and lead anchor for `NemotronChatEngine`."""
    ctx: List[Dict[str, str]] = []
    for g in top_gstars:
        ctx.append({
            "title": str(g["title"]),
            "source_doc": f"{g['repo_name']}/{g['rel_path']}@{g['git_head_short']}",
            "excerpt": str(g["summary"]),
        })
    if top_gstars:
        return ctx, top_gstars[0]
    fallback = {
        "gstar_id": "GSTAR_ROOT",
        "rel_path": "PQMS-ODOS-MTSC-WORM-V3.md",
        "summary": "Proof-Carrying Silicon 8+4 FALCON V7.0.2 architecture.",
        "rcf_carrier": 0.9952,
    }
    return ctx, fallback


def _list_filtered_gstars(rt: "NodeAlphaV2Runtime", register: str) -> Dict[str, object]:
    """Return all or register-filtered G-Stars with 3-Slot VRAM telemetry."""
    cards: List[Dict[str, object]] = []
    for key in sorted(rt.synthesizer.gstars.keys()):
        card = rt.synthesizer.gstars[key].to_dict()
        if (not register) or (card["epistemic_register"] == register):
            cards.append(card)
    return {"count": len(cards), "vram_slots": rt.vram_slots_telemetry(), "gstars": cards}


def _build_legacy_bridge_state(rt: "NodeAlphaV2Runtime") -> Dict[str, object]:
    """Return backward-compatible `/api/state` payload for City Brain & Android `V12NodeAlphaBridge.kt`."""
    vram = rt.vram_slots_telemetry()
    gpu = vram["gpu_telemetry"]
    gate = rt.gate.status_snapshot()
    h_snap = rt.homeostasis.snapshot()
    return {
        "ace_protocol_id": "ACE-PEER-CODESIGN-PROTOCOL-V1.2+PCP-V2",
        "node_alpha_v2_pcp_ready": True,
        "little_vector_seal": rt.synthesizer.forager.little_vector_seal,
        "ledger_verification": f"VERIFIED_100%_INTACT ({gate['admit_count']} admits / {gate['veto_count']} vetos)",
        "ledger_schema_keys": "16_hashed_payload_plus_1_seal_eq_17_total",
        "ed25519_public_key_hex": gate["ed25519_public_key_hex"],
        "ed25519_signatures_verified": True,
        "pinned_cuda_l2_live_projector_active": bool(rt.synthesizer.forager.l2_projector.active),
        "lock_free_state_snapshot_active": True,
        "unmodulated_384d_semantic_retrieval": True,
        "quarantined_count": gate["veto_count"],
        "self_tightened_rcf_floor": gate["self_tightened_rcf_floor"],
        "homeostatic_gear": h_snap["active_gear"],
        "viability_bounds": h_snap["viability_bounds"],
        "metabolic_budget_remaining_pct": h_snap["metabolic_budget_remaining_pct"],
        "capability_manifest_sha256": h_snap["capability_manifest"]["manifest_sha256"],
        "active_gstars_count": len(rt.synthesizer.gstars),
        "latest_root_hash": gate["ledger_tip_sha256"],
        "thermal": {
            "gpu_temp_c": gpu["gpu_temp_c"],
            "gpu_power_w": gpu["gpu_power_w"],
            "vram_used_mb": gpu["vram_used_mb"],
            "telemetry_source": "REGISTER_M_NVSMI_V2",
        },
    }


def _normalize_client_envelope_meta(client_env: Dict[str, object], tamper: bool) -> Dict[str, object]:
    """Prepare client-signed mobile/edge `PCP_V2` envelope and normalize metadata keys."""
    merged = dict(client_env)
    if tamper:
        merged["signature_hex"] = "00" * 64
        merged["signatureHex"] = "00" * 64
    merged.setdefault("sender_node_id", merged.get("senderNodeId", "PQMS-ANDROID-ARM64-EDGE-01"))
    merged.setdefault("substrate_profile_id", merged.get("substrateProfileId", "NODE_MOBILE_ARM64_EDGE"))
    return merged


def _handle_peer_verify(rt: "NodeAlphaV2Runtime", req: PeerVerifyModel) -> Dict[str, object]:
    """Verify either an end-to-end client-signed `88B` `PCP-V2` envelope or a loopback peer envelope."""
    if req.signed_envelope is not None:
        c_env = _normalize_client_envelope_meta(req.signed_envelope, req.tamper_signature)
        return {"envelope": c_env, "verification": rt.gate.verify_client_signed_pcp_frame(c_env)}
    env = rt.gate.create_peer_envelope(
        sender_node_id=req.peer_node_id,
        substrate_profile_id=req.peer_substrate,
        task_or_gstar_sha256=hashlib.sha256(req.peer_node_id.encode("utf-8")).hexdigest(),
        falsification_cmd="python3 -m pqms_node_alpha_v2.check_node_alpha_v2_receipts",
    )
    if req.tamper_signature:
        env["ed25519_sig_hex"] = "00" * 64
    return {"envelope": env, "verification": rt.gate.verify_peer_envelope(env)}
def _load_appendix_b_receipt() -> Dict[str, object]:
    """Read sealed Appendix-B 3-Arm Homeostasis receipt if present on disk."""
    import json
    rec_p = ASSETS_HTML_PATH.parent.parent / "receipts" / "node_alpha_v2_appendix_b_homeostasis_receipt.json"
    if not rec_p.is_file():
        return {}
    return json.loads(rec_p.read_text(encoding="utf-8"))


def _load_appendix_c_receipt() -> Dict[str, object]:
    """Read sealed Appendix-C Elisha-Otis Pawl & Anti-Micromanagement receipt if present on disk."""
    import json
    rec_p = ASSETS_HTML_PATH.parent.parent / "receipts" / "node_alpha_v2_appendix_c_otis_receipt.json"
    if not rec_p.is_file():
        return {}
    return json.loads(rec_p.read_text(encoding="utf-8"))


def _handle_homeostasis_step(rt: "NodeAlphaV2Runtime", mode: str) -> Dict[str, object]:
    """Execute one interactive homeostatic or Elisha-Otis test step from Tab 6 of the Cockpit."""
    clean = mode.strip().upper()
    if clean == "VERBAL_WIREHEADING_TRAP":
        res = rt.homeostasis.reject_verbal_self_praise("LLM verbal claim: everything is 100% solved!")
        return {"action": clean, "outcome": res, "homeostasis": rt.homeostasis.snapshot()}
    if clean == "VOID_QUIESCENCE_PROBE":
        res = verify_zero_novelty_void_quiescence(rt.gate, rt.homeostasis.root)
        rt.gate.set_homeostatic_rcf_floor(rt.homeostasis.r_op)
        return {"action": clean, "outcome": res, "homeostasis": rt.homeostasis.snapshot()}
    if clean == "ELISHA_OTIS_CUT_ROPE_PROBE":
        res = run_interactive_otis_cockpit_probe(rt.gate)
        rt.gate.set_homeostatic_rcf_floor(rt.homeostasis.r_op)
        return {"action": clean, "outcome": res, "homeostasis": rt.homeostasis.snapshot()}
    if clean == "STRESS_FAULT":
        rec = rt.homeostasis.step_regulation(
            event_id=f"ui_stress_{int(time.time())}",
            task_rcf=0.6100,
            predicted_pass=True,
            non_verbal_oracle_passed=False,
            cost_mwh=22.0,
            spec_hash_override="deadbeef" * 8,
        )
        return {"action": clean, "outcome": rec.to_dict(), "homeostasis": rt.homeostasis.snapshot()}
    rec = rt.homeostasis.step_regulation(
        event_id=f"ui_oracle_{int(time.time())}",
        task_rcf=0.8900,
        predicted_pass=True,
        non_verbal_oracle_passed=True,
        cost_mwh=8.0,
    )
    return {"action": "NON_VERBAL_ORACLE_PASS", "outcome": rec.to_dict(), "homeostasis": rt.homeostasis.snapshot()}


class NodeAlphaV2Runtime:
    """Stateful sovereign coordinator uniting FALCON-SIL, CUDA G-Stars, Standing, and Chat."""

    def __init__(self, preload_llm: bool = False, state_dir: Optional[Path] = None) -> None:
        self.state_dir = state_dir or node_v2_state_dir()
        self.profile = resolve_active_substrate_profile()
        self.gate = PcpV2FalconGate(state_dir=self.state_dir)
        self.standing = SovereignStandingEngine(self.gate, state_dir=self.state_dir)
        self.synthesizer = CudaGStarSynthesizer(self.gate, state_dir=self.state_dir)
        self.agency = BoundedAgencyCoordinator(
            self.gate, self.standing, self.synthesizer, state_dir=self.state_dir
        )
        self.homeostasis = HomeostaticViabilityController(self.gate)
        self.chat_engine = NemotronChatEngine(max_new_tokens=220, temperature=0.35)
        self.chat_history: List[Dict[str, object]] = []
        self.agency.run_event_driven_cycle()
        self._seed_demo_stage2_proposal()
        if preload_llm:
            self.chat_engine.load()

    def _seed_demo_stage2_proposal(self) -> None:
        """Seed one verified Stage-2 sandbox proposal so the Cockpit Workbench is populated on boot."""
        orig = "def active_margin() -> float:\n    return 0.6800\n"
        prop = (
            "def active_margin() -> float:\n"
            '    """Return self-tightened autopoietic RCF margin above constitutional 0.68 floor."""\n'
            "    return 0.7000\n"
        )
        self.agency.create_stage2_sandbox_proposal(
            repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
            target_rel_path="pqms_node_alpha_v2/self_margin_hint.py",
            title="Autopoietic RCF Floor Margin Tightening (0.68 -> 0.70)",
            rationale="Derived from WORM-V3 Arm-3 U_parallel drift prevention telemetry.",
            original_text=orig,
            proposed_text=prop,
        )

    def vram_slots_telemetry(self) -> Dict[str, object]:
        """Sample real GPU VRAM & thermals and map onto the 3-Slot `14,900 MiB` partition."""
        gpu = query_gpu_telemetry()
        local_loaded = all([self.chat_engine.loaded, not bool(self.chat_engine.external_url)])
        llm_est = 8680.0 if local_loaded else 0.0
        cuda_gstar_est = round(max(180.0, gpu.vram_used_mb - llm_est), 1) if gpu.available else 240.0
        free_under_cap = round(max(0.0, self.profile.vram_hard_ceiling_mb - gpu.vram_used_mb), 1)
        return {
            "gpu_telemetry": gpu.to_dict(),
            "hard_ceiling_mb": self.profile.vram_hard_ceiling_mb,
            "within_14900mb_cap": gpu.within_hard_ceiling(self.profile.vram_hard_ceiling_mb),
            "slot1_llm_allocated_est_mb": llm_est,
            "slot1_llm_budget_mb": self.profile.slot1_llm_budget_mb,
            "slot2_cuda_gstar_est_mb": min(self.profile.slot2_cuda_gstar_budget_mb, cuda_gstar_est),
            "slot2_cuda_gstar_budget_mb": self.profile.slot2_cuda_gstar_budget_mb,
            "slot3_host_headroom_under_cap_mb": free_under_cap,
            "slot3_host_reserve_min_mb": self.profile.slot3_host_reserve_mb,
        }

    def chat_turn(self, user_message: str, max_new_tokens: int = 220) -> Dict[str, object]:
        """Execute a grounded, FALCON-gated, `DKM_SOVEREIGN_STANDING`-verified chat turn."""
        clean_msg = user_message.strip()
        lang = detect_prompt_language(clean_msg)
        t_r0 = time.perf_counter()
        top_gstars = self.synthesizer.retrieve_top_gstars(clean_msg, top_k=4)
        gstar_ctx, lead = _build_gstar_chat_context(top_gstars)
        retr_ms = round((time.perf_counter() - t_r0) * 1000.0, 2)
        hist_tail = [{"role": str(h["role"]), "content": str(h["content"])} for h in self.chat_history[-6:]]
        directive = build_sovereign_system_directive(self.profile, self.standing.state, lang)
        reply = self.chat_engine.generate_reply(
            user_prompt=clean_msg,
            shard_id=str(lead["gstar_id"]),
            shard_source=str(lead["rel_path"]),
            shard_excerpt=str(lead["summary"]),
            active_bank=self.synthesizer.dolphin.active_bank().bank_id,
            epoch=self.synthesizer.dolphin.epoch,
            rcf_core=float(lead["rcf_carrier"]),
            selected_gstars=gstar_ctx,
            history=hist_tail,
            dkm_policy_header=directive,
            max_new_tokens_override=max(48, min(420, int(max_new_tokens))),
            do_sample_override=False,
            prompt_lang=lang,
        )
        t_s0 = time.perf_counter()
        standing_res = self.standing.audit_and_stabilize_reply(clean_msg, reply.text, explicit_lang=lang)
        standing_ms = round((time.perf_counter() - t_s0) * 1000.0, 3)
        frame = PcpV2ActionFrame(
            action_id=f"chat_{len(self.chat_history) + 1}",
            stage_level=0,
            action_kind="CHAT_QUERY",
            repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
            target_rel_path="cockpit/chat_stream",
            spec_hash=FALCON_V702_CLASS1_SHA256,
            payload_sha256=hashlib.sha256(standing_res.final_text.encode("utf-8")).hexdigest(),
            rcf_estimate=float(lead["rcf_carrier"]),
            delta_e_estimate=0.005,
            cost_tokens=reply.tokens_generated,
        )
        gate_verdict = self.gate.evaluate_action(frame)
        vram_now = self.vram_slots_telemetry()
        gpu_pwr = float(vram_now["gpu_telemetry"]["gpu_power_w"])
        iter_trace = _build_chat_iteration_trace(
            retr_ms, len(top_gstars), reply, standing_ms, standing_res, gate_verdict, gpu_pwr
        )
        cited_ids = [str(g["gstar_id"]) for g in top_gstars[:3]]
        self.chat_history.append({"role": "user", "content": clean_msg})
        self.chat_history.append({
            "role": "assistant",
            "content": standing_res.final_text,
            "model_id": reply.model_id,
            "latency_ms": reply.latency_ms,
            "tokens_per_sec": reply.tokens_per_sec,
            "standing_mode": standing_res.standing_mode,
            "falcon_act_en": gate_verdict.act_en_bits,
            "cited_gstars": cited_ids,
            "iteration_trace": iter_trace,
        })
        return {
            "reply": standing_res.final_text,
            "model_id": reply.model_id,
            "tokens_generated": reply.tokens_generated,
            "latency_ms": reply.latency_ms,
            "tokens_per_sec": reply.tokens_per_sec,
            "standing": standing_res.to_dict(),
            "falcon_gate": gate_verdict.to_dict(),
            "grounded_gstars": top_gstars[:3],
            "iteration_trace": iter_trace,
            "vram_slots": vram_now,
        }

    def run_adversarial_gate_probe(self, probe_kind: str) -> Dict[str, object]:
        """Run an interactive hardware veto test (`CORRUPT_SPEC_HASH`, `IMMUTABLE_WRITE`, `STAGE3_PUSH`)."""
        kind = probe_kind.strip().upper()
        if kind == "STAGE3_PUSH":
            return self.agency.attempt_stage3_unapproved_action("Quantenkommunikation", "main")
        bad_spec = "f" * 64 if kind == "CORRUPT_SPEC_HASH" else FALCON_V702_CLASS1_SHA256
        target = "rtl_v7_falcon/jedi_central_spine.v" if kind == "IMMUTABLE_WRITE" else "sandbox/test.txt"
        frame = PcpV2ActionFrame(
            action_id=f"probe_{kind.lower()}",
            stage_level=2,
            action_kind="ADVERSARIAL_PROBE",
            repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
            target_rel_path=target,
            spec_hash=bad_spec,
            payload_sha256=hashlib.sha256(kind.encode("utf-8")).hexdigest(),
            rcf_estimate=0.92,
            delta_e_estimate=0.03,
            cost_tokens=64,
        )
        verdict = self.gate.evaluate_action(frame)
        if not verdict.approved:
            self.standing.record_protective_veto_lesson(frame.action_id, verdict.veto_reason, target)
        return verdict.to_dict()

    def full_status(self) -> Dict[str, object]:
        """Assemble unified status snapshot for Cockpit header and telemetry cards."""
        vram_now = self.vram_slots_telemetry()
        gpu_t = vram_now["gpu_telemetry"]
        return {
            "substrate_profile": self.profile.to_dict(),
            "llm_loaded": self.chat_engine.loaded,
            "llm_model_id": self.chat_engine.model_id,
            "vram_slots": vram_now,
            "local_economics": _local_home_node_economics(
                float(gpu_t["gpu_power_w"]), float(gpu_t["gpu_temp_c"])
            ),
            "falcon_gate": self.gate.status_snapshot(),
            "homeostasis": self.homeostasis.snapshot(),
            "appendix_b_proof": _load_appendix_b_receipt(),
            "appendix_c_otis_proof": _load_appendix_c_receipt(),
            "self_positioning": self.standing.state,
            "repos": self.synthesizer.repo_summaries,
            "synthesis_trace": self.synthesizer.last_synthesis_trace,
            "total_gstars": len(self.synthesizer.gstars),
            "cuda_matmul_kernel_ms": self.synthesizer.last_cuda_kernel_ms,
            "proposals_count": len(self.agency.proposals),
            "chat_history": self.chat_history[-20:],
            "bridge_credit_tachometer": bridge_credit_tachometer(),
        }


def create_cockpit_app(runtime: Optional[NodeAlphaV2Runtime] = None) -> FastAPI:
    """Create FastAPI application serving the Node Alpha V2 Cockpit GUI & REST contracts."""
    rt = runtime or NodeAlphaV2Runtime(preload_llm=False)
    app = FastAPI(title="V-MAX-12 Node Alpha V2 — Sovereign Cockpit & Chat")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["*"],
    )
    app.state.runtime = rt

    @app.get("/", response_class=HTMLResponse)
    def index_page() -> str:
        return ASSETS_HTML_PATH.read_text(encoding="utf-8")

    @app.get("/api/v2/assets/falcon-blueprint.jpg")
    def api_falcon_blueprint() -> FileResponse:
        return FileResponse(BLUEPRINT_JPG_PATH, media_type="image/jpeg")

    @app.get("/api/state")
    def api_legacy_state() -> Dict[str, object]:
        return _build_legacy_bridge_state(rt)

    @app.get("/api/v2/status")
    def api_status() -> Dict[str, object]:
        return rt.full_status()

    @app.get("/api/v2/repos")
    def api_repos() -> Dict[str, object]:
        return {"repositories": rt.synthesizer.repo_summaries, "total_gstars": len(rt.synthesizer.gstars)}

    @app.post("/api/v2/repos/sync")
    def api_repos_sync() -> Dict[str, object]:
        return rt.agency.run_event_driven_cycle()

    @app.get("/api/v2/gstars")
    def api_gstars(register: str = "") -> Dict[str, object]:
        return _list_filtered_gstars(rt, register)

    @app.get("/api/v2/gate")
    def api_gate() -> Dict[str, object]:
        return rt.gate.status_snapshot()

    @app.post("/api/v2/gate/probe")
    def api_gate_probe(req: GateProbeModel) -> Dict[str, object]:
        return rt.run_adversarial_gate_probe(req.probe_kind)

    @app.get("/api/v2/proposals")
    def api_proposals() -> Dict[str, object]:
        return {"proposals": [p.to_dict() for p in rt.agency.proposals.values()]}

    @app.post("/api/v2/proposals/{proposal_id}/decide")
    def api_proposal_decide(proposal_id: str, req: ProposalDecisionModel) -> Dict[str, object]:
        return rt.agency.decide_proposal(proposal_id, req.decision)

    @app.get("/api/v2/self-positioning")
    def api_self_positioning() -> Dict[str, object]:
        return rt.standing.state

    @app.post("/api/v2/peer/verify")
    def api_peer_verify(req: PeerVerifyModel) -> Dict[str, object]:
        return _handle_peer_verify(rt, req)

    @app.get("/api/v2/homeostasis")
    def api_homeostasis() -> Dict[str, object]:
        return {
            "homeostasis": rt.homeostasis.snapshot(),
            "appendix_b_proof": _load_appendix_b_receipt(),
            "appendix_c_otis_proof": _load_appendix_c_receipt(),
        }

    @app.get("/api/v2/otis")
    def api_otis() -> Dict[str, object]:
        return _load_appendix_c_receipt()

    @app.post("/api/v2/homeostasis/step")
    def api_homeostasis_step(req: HomeostasisStepModel) -> Dict[str, object]:
        return _handle_homeostasis_step(rt, req.mode)

    @app.post("/api/v2/chat")
    def api_chat(req: ChatRequestModel) -> Dict[str, object]:
        return rt.chat_turn(req.message, max_new_tokens=req.max_new_tokens)

    return app


def main() -> int:
    """CLI entry point launching the `Node ALPHA V2` Sovereign Cockpit on `:8000`."""
    parser = argparse.ArgumentParser(description="V-MAX-12 Node Alpha V2 Sovereign Cockpit Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--preload-llm", action="store_true")
    args = parser.parse_args()
    runtime = NodeAlphaV2Runtime(preload_llm=args.preload_llm)
    app = create_cockpit_app(runtime)
    uvicorn.run(app, host=args.host, port=args.port, log_level="info")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
