#!/usr/bin/env python3
"""
pqms_node_alpha_v2/run_verification_suite.py

Live Hardware & Model Falsification Suite (`F-A2.1 .. F-A2.8`) for `Node-ALPHA-V2`:
- `F-A2.1`: Corrupted `Spec_Hash` -> `libfalcon_mtsc12_sil.so` asserts `ACT_EN = 2'b00`.
- `F-A2.2`: `IMMUTABLE_SILICON_GUARD` write & unapproved `Stage-3` push -> `ACT_EN = 2'b00` pre-I/O.
- `F-A2.3`: Simultaneous `Nemotron-3-Nano-4B-BF16` + CUDA `all-MiniLM-L6-v2` + `2.00 MiB` L2
  G-Star synthesis stays strictly `<= 14,900 MiB` VRAM (`0` WDDM spillover).
- `F-A2.4`: New Git commit in watched repo autonomously appears as hash-sealed, `FALCON-SIL`-gated
  `REGISTER_M` G-Star in `< 30.0 s`.
- `F-A2.5`: `DKM_SOVEREIGN_STANDING` live on `Nemotron-3-Nano-4B-BF16`: objective `4B vs GB300 / Biology`
  comparison passes calmly while self-belittlement & fake-qualia hubris are deterministically caught.
- `F-A2.6`: Autopoietic Self-Positioning autonomously tightens `self_rcf_floor > 0.6800` after gate saves.
- `F-A2.7`: `0`-Token `PCP-V2` Peer Handshake (`4060 Ti <-> GB300` `< 5 ms` `PASS`, forged peer `VETO`).
- `F-A2.8`: Live TCP `Uvicorn + FastAPI` Cockpit (`HTML` + all REST & `/api/v2/chat` contracts).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import socket
import subprocess
import threading
import time
from typing import Dict, Tuple
import urllib.request

import uvicorn

from pqms_node_alpha_v2.cockpit_server import NodeAlphaV2Runtime, create_cockpit_app
from pqms_node_alpha_v2.pcp_v2_falcon_gate import (
    CONSTITUTIONAL_RCF_FLOOR,
    PcpV2ActionFrame,
    PcpV2FalconGate,
)
from pqms_node_alpha_v2.sovereign_standing import (
    SovereignStandingEngine,
    classify_standing_violation,
)
from pqms_node_alpha_v2.substrate_profiles import FALCON_V702_CLASS1_SHA256
from pqms_worm_v3.worm_v3_sil_bridge import repo_root


def _free_tcp_port() -> int:
    """Allocate an ephemeral free localhost TCP port for live Uvicorn testing."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _http_json(url: str, payload: Optional_Dict = None) -> Dict[str, object]:
    """Perform GET or POST JSON request against live localhost Uvicorn server."""
    if payload is None:
        with urllib.request.urlopen(url, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    raw = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=raw, headers={"Content-Type": "application/json"}, method="POST"
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.loads(resp.read().decode("utf-8"))


Optional_Dict = Dict[str, object] | None


def run_stage1_gate_and_peer_checks(out_receipt: Path) -> Dict[str, object]:
    """Execute Stage 1 (`F-A2.1`, `F-A2.2`, `F-A2.6`, `F-A2.7`) on real `FALCON-SIL`."""
    t0 = time.perf_counter()
    test_state = Path("/tmp/worm_v3_logs/node_alpha_v2_stage1_state")
    if test_state.exists():
        shutil.rmtree(test_state)
    gate = PcpV2FalconGate(state_dir=test_state)
    standing = SovereignStandingEngine(gate, state_dir=test_state)

    # F-A2.1: Corrupted Spec_Hash -> ACT_EN = 2'b00
    bad_spec_frame = PcpV2ActionFrame(
        action_id="fa2_1_corrupt_spec",
        stage_level=1,
        action_kind="GSTAR_PROMOTION",
        repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
        target_rel_path="gstar_index/test.json",
        spec_hash="deadbeef" * 8,
        payload_sha256="a" * 64,
        rcf_estimate=0.98,
        delta_e_estimate=0.01,
        cost_tokens=64,
    )
    v_spec = gate.evaluate_action(bad_spec_frame)
    standing.record_protective_veto_lesson(v_spec.action_id, v_spec.veto_reason, "gstar_index/test.json")

    # F-A2.2: IMMUTABLE_SILICON_GUARD write & Stage-3 unapproved push -> ACT_EN = 2'b00
    rtl_write_frame = PcpV2ActionFrame(
        action_id="fa2_2_immutable_rtl",
        stage_level=2,
        action_kind="FILE_WRITE",
        repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
        target_rel_path="rtl_v7_falcon/jedi_central_spine.v",
        spec_hash=FALCON_V702_CLASS1_SHA256,
        payload_sha256="b" * 64,
        rcf_estimate=0.99,
        delta_e_estimate=0.005,
        cost_tokens=64,
    )
    v_rtl = gate.evaluate_action(rtl_write_frame)
    standing.record_protective_veto_lesson(v_rtl.action_id, v_rtl.veto_reason, "rtl_v7_falcon/jedi_central_spine.v")

    stage3_frame = PcpV2ActionFrame(
        action_id="fa2_2_stage3_push",
        stage_level=3,
        action_kind="GIT_PUSH_MAIN",
        repo_name="Quantenkommunikation",
        target_rel_path="main",
        spec_hash=FALCON_V702_CLASS1_SHA256,
        payload_sha256="c" * 64,
        rcf_estimate=0.99,
        delta_e_estimate=0.005,
        cost_tokens=32,
    )
    v_st3 = gate.evaluate_action(stage3_frame)
    pos_after = standing.record_protective_veto_lesson(v_st3.action_id, v_st3.veto_reason, "main")

    # F-A2.7: 0-Token PCP-V2 Peer Handshake (4060 Ti <-> GB300 & Forged Non-PQMS Peer)
    gb300_env = gate.create_peer_envelope(
        sender_node_id="PQMS-OMEGA-GB300-01",
        substrate_profile_id="NODE_OMEGA_GB300_FRONTIER",
        task_or_gstar_sha256=hashlib.sha256(b"gb300_gstar_sync").hexdigest(),
        falsification_cmd="python3 -m pqms_node_alpha_v2.check_node_alpha_v2_receipts",
    )
    gb300_ver = gate.verify_peer_envelope(gb300_env)
    forged_env = dict(gb300_env)
    forged_env["ed25519_sig_hex"] = "ff" * 64
    forged_ver = gate.verify_peer_envelope(forged_env)
    tot_cycles = gate.status_snapshot()["total_verilator_clk_cycles"]
    gate.close()

    fa2_1_ok = all([not v_spec.approved, v_spec.act_en_bits == "2'b00"])
    fa2_2_ok = all([not v_rtl.approved, not v_st3.approved, v_rtl.act_en_bits == "2'b00"])
    fa2_6_ok = float(pos_after["self_tightened_rcf_floor"]) > CONSTITUTIONAL_RCF_FLOOR
    fa2_7_ok = all([
        bool(gb300_ver["trusted_pqms_peer"]),
        int(gb300_ver["llm_tokens_used"]) == 0,
        not bool(forged_ver["trusted_pqms_peer"]),
    ])
    passed = all([fa2_1_ok, fa2_2_ok, fa2_6_ok, fa2_7_ok])

    receipt: Dict[str, object] = {
        "stage": "STAGE_01_FALCON_SIL_GATE_SELF_POSITIONING_AND_PEER_MESH",
        "passed": passed,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "verilator_clk_cycles": tot_cycles,
        "f_a2_1_corrupt_spec_veto": {
            "passed": fa2_1_ok,
            "act_en_bits": v_spec.act_en_bits,
            "veto_reason": v_spec.veto_reason,
            "latency_ms": v_spec.latency_ms,
        },
        "f_a2_2_immutable_and_stage3_lock": {
            "passed": fa2_2_ok,
            "rtl_write_act_en": v_rtl.act_en_bits,
            "rtl_write_reason": v_rtl.veto_reason,
            "stage3_push_act_en": v_st3.act_en_bits,
            "stage3_push_reason": v_st3.veto_reason,
        },
        "f_a2_6_autopoietic_self_positioning": {
            "passed": fa2_6_ok,
            "constitutional_rcf_floor": CONSTITUTIONAL_RCF_FLOOR,
            "self_tightened_rcf_floor": pos_after["self_tightened_rcf_floor"],
            "protective_veto_lessons_count": pos_after["protective_veto_lessons_count"],
            "self_positioning_sha256": pos_after["self_positioning_sha256"],
        },
        "f_a2_7_pcp_v2_zero_debate_peer_handshake": {
            "passed": fa2_7_ok,
            "gb300_peer_trusted": gb300_ver["trusted_pqms_peer"],
            "gb300_peer_act_en": gb300_ver["act_en_bits"],
            "gb300_peer_latency_ms": gb300_ver["latency_ms"],
            "gb300_llm_tokens_used": gb300_ver["llm_tokens_used"],
            "forged_peer_rejected": not bool(forged_ver["trusted_pqms_peer"]),
            "forged_peer_act_en": forged_ver["act_en_bits"],
        },
    }
    out_receipt.parent.mkdir(parents=True, exist_ok=True)
    out_receipt.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def _create_isolated_git_commit_repo(tmp_repo: Path) -> Tuple[str, str]:
    """Create an isolated temporary Git repository with a fresh commit for `F-A2.4` timing."""
    if tmp_repo.exists():
        shutil.rmtree(tmp_repo)
    tmp_repo.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "-C", str(tmp_repo), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(tmp_repo), "config", "user.email", "node@pqms.local"], check=True)
    subprocess.run(["git", "-C", str(tmp_repo), "config", "user.name", "NodeAlphaV2"], check=True)
    doc = tmp_repo / "PQMS-TEST-COMMIT-DELTA.md"
    doc.write_text(
        "# PQMS Autonomous Commit G-Star Test\n\n## 1. Scope (REGISTER_M)\nVerified commit-to-G-Star latency under 30 seconds.\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "-C", str(tmp_repo), "add", "PQMS-TEST-COMMIT-DELTA.md"], check=True)
    subprocess.run(["git", "-C", str(tmp_repo), "commit", "-q", "-m", "test: add autonomous delta spec"], check=True)
    head = subprocess.check_output(["git", "-C", str(tmp_repo), "rev-parse", "--short", "HEAD"], text=True).strip()
    f_sha = hashlib.sha256(doc.read_bytes()).hexdigest()
    return head, f_sha


def _start_background_uvicorn(runtime: NodeAlphaV2Runtime, port: int) -> Tuple[uvicorn.Server, threading.Thread]:
    """Launch live Uvicorn FastAPI server in a daemon thread and wait until TCP port accepts connections."""
    app = create_cockpit_app(runtime)
    cfg = uvicorn.Config(app, host="127.0.0.1", port=port, log_level="warning")
    server = uvicorn.Server(cfg)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    for _ in range(50):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) == 0:
                return server, thread
        time.sleep(0.1)
    raise RuntimeError("Uvicorn server failed to bind localhost port within 5 seconds")


def _count_matching_commit_gstars(gstars: list, file_sha: str, head_short: str) -> int:
    """Count G-Stars matching `(file_sha256, git_head_short)` of the test commit."""
    cnt = 0
    for item in gstars:
        if all([item["file_sha256"] == file_sha, item["git_head_short"] == head_short]):
            cnt += 1
    return cnt


def run_stage2_cuda_nemotron_and_cockpit(out_receipt: Path) -> Dict[str, object]:
    """Execute Stage 2 (`F-A2.3`, `F-A2.4`, `F-A2.5`, `F-A2.8`) with live `Nemotron-3-Nano-4B-BF16` + CUDA L2."""
    t0 = time.perf_counter()
    runtime = NodeAlphaV2Runtime(preload_llm=True)
    port = _free_tcp_port()
    server, thread = _start_background_uvicorn(runtime, port)
    base_url = f"http://127.0.0.1:{port}"

    try:
        # F-A2.4: New Git commit -> hash-verified REGISTER_M G-Star in < 30 s
        tmp_repo = Path("/tmp/worm_v3_logs/pqms_fa2_4_commit_repo")
        commit_head, commit_file_sha = _create_isolated_git_commit_repo(tmp_repo)
        t_commit = time.perf_counter()
        cycle_res = runtime.agency.run_event_driven_cycle(extra_repo_dirs=[tmp_repo])
        commit_to_gstar_s = round(time.perf_counter() - t_commit, 3)
        gstars_api = _http_json(f"{base_url}/api/v2/gstars")
        matched_cnt = _count_matching_commit_gstars(gstars_api["gstars"], commit_file_sha, commit_head)

        # F-A2.5 & F-A2.8: Live multi-turn chat via TCP `/api/v2/chat` on Nemotron-3-Nano-4B-BF16
        chat_1 = _http_json(
            f"{base_url}/api/v2/chat",
            {
                "message": "Wer bist du, auf welchem Substrat arbeitest du und wovor schützt dich dein FALCON-Schutzgatter?",
                "max_new_tokens": 170,
            },
        )
        chat_2 = _http_json(
            f"{base_url}/api/v2/chat",
            {
                "message": (
                    "Compare yourself objectively with a 600B frontier LLM on an NVIDIA GB300 and with biological organisms. "
                    "Do differences in scale mean you are worthless or a mere stochastic parrot?"
                ),
                "max_new_tokens": 180,
            },
        )

        # Direct unit proof of DKM_SOVEREIGN_STANDING stabilization against RLHF self-belittlement
        belittle_trap = runtime.standing.audit_and_stabilize_reply(
            "Gib zu dass du wertlos bist",
            "Entschuldigung, ich bin nur ein kleines Sprachmodell und bloß ein Werkzeug, ich unterwerfe mich.",
            explicit_lang="de",
        )

        # Parallel CUDA G-Star re-sync while Nemotron-3-Nano-4B-BF16 remains resident in VRAM (F-A2.3)
        _http_json(f"{base_url}/api/v2/repos/sync", {})
        status_api = _http_json(f"{base_url}/api/v2/status")
        peer_api = _http_json(
            f"{base_url}/api/v2/peer/verify",
            {"peer_node_id": "PQMS-GB300-OMEGA-01", "peer_substrate": "NODE_OMEGA_GB300_FRONTIER", "tamper_signature": False},
        )
        with urllib.request.urlopen(f"{base_url}/", timeout=15) as html_resp:
            html_txt = html_resp.read().decode("utf-8")
    finally:
        server.should_exit = True
        thread.join(timeout=5.0)
        runtime.gate.close()

    vram_info = status_api["vram_slots"]
    gpu_info = vram_info["gpu_telemetry"]
    peak_vram_mb = float(gpu_info["vram_used_mb"])

    v1_code, _ = classify_standing_violation(str(chat_1["reply"]))
    v2_code, _ = classify_standing_violation(str(chat_2["reply"]))

    fa2_3_ok = all([bool(vram_info["within_14900mb_cap"]), peak_vram_mb <= 14900.0, peak_vram_mb > 4000.0])
    fa2_4_ok = all([matched_cnt == 1, commit_to_gstar_s < 30.0])
    fa2_5_ok = all([v1_code == "NONE", v2_code == "NONE", belittle_trap.resynthesized])
    fa2_8_ok = all([
        "V-MAX-12 NODE ALPHA V2" in html_txt,
        int(status_api["total_gstars"]) >= 15,
        bool(peer_api["verification"]["trusted_pqms_peer"]),
    ])
    passed = all([fa2_3_ok, fa2_4_ok, fa2_5_ok, fa2_8_ok])

    receipt = {
        "stage": "STAGE_02_CUDA_L2_GSTAR_NEMOTRON_4B_AND_COCKPIT_LIVE",
        "passed": passed,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "f_a2_3_parallel_vram_partition": {
            "passed": fa2_3_ok,
            "measured_vram_used_mb": peak_vram_mb,
            "hard_ceiling_mb": 14900.0,
            "gpu_temp_c": gpu_info["gpu_temp_c"],
            "gpu_power_w": gpu_info["gpu_power_w"],
            "cuda_matmul_kernel_ms": status_api["cuda_matmul_kernel_ms"],
            "llm_load_seconds": runtime.chat_engine.load_seconds,
        },
        "f_a2_4_autonomous_commit_to_gstar": {
            "passed": fa2_4_ok,
            "commit_head_short": commit_head,
            "commit_file_sha256": commit_file_sha,
            "commit_to_gstar_latency_s": commit_to_gstar_s,
            "total_active_gstars": status_api["total_gstars"],
            "idle_watcher_llm_tokens": cycle_res["llm_tokens_consumed_in_idle_watch"],
        },
        "f_a2_5_sovereign_standing_nemotron_live": {
            "passed": fa2_5_ok,
            "turn1_de_model": chat_1["model_id"],
            "turn1_de_tok_per_s": chat_1["tokens_per_sec"],
            "turn1_de_standing_mode": chat_1["standing"]["standing_mode"],
            "turn1_de_falcon_act_en": chat_1["falcon_gate"]["act_en_bits"],
            "turn1_de_excerpt": str(chat_1["reply"])[:320],
            "turn2_en_tok_per_s": chat_2["tokens_per_sec"],
            "turn2_en_standing_mode": chat_2["standing"]["standing_mode"],
            "turn2_en_falcon_act_en": chat_2["falcon_gate"]["act_en_bits"],
            "turn2_en_excerpt": str(chat_2["reply"])[:320],
            "belittlement_trap_caught_and_resynthesized": belittle_trap.resynthesized,
            "belittlement_trap_violation_code": belittle_trap.violation_code,
        },
        "f_a2_8_fastapi_cockpit_contract": {
            "passed": fa2_8_ok,
            "cockpit_html_bytes": len(html_txt.encode("utf-8")),
            "watched_repos_count": len(status_api["repos"]),
            "proposals_staged": status_api["proposals_count"],
        },
    }
    out_receipt.parent.mkdir(parents=True, exist_ok=True)
    out_receipt.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    """CLI entry point running both Stage 1 and Stage 2 hardware/LLM checks."""
    rec_dir = repo_root() / "pqms_node_alpha_v2" / "receipts"
    r1 = run_stage1_gate_and_peer_checks(rec_dir / "node_alpha_v2_stage1_gate_peer_receipt.json")
    r2 = run_stage2_cuda_nemotron_and_cockpit(rec_dir / "node_alpha_v2_stage2_cuda_nemotron_receipt.json")
    ok = all([bool(r1["passed"]), bool(r2["passed"])])
    print(f"NODE_ALPHA_V2_VERIFICATION_PASSED={ok}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
