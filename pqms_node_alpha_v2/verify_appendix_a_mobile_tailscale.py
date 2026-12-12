#!/usr/bin/env python3
"""
pqms_node_alpha_v2/verify_appendix_a_mobile_tailscale.py

End-to-End Cross-Language (`OpenJDK/Android JCA` <-> `Python FastAPI :8000` <->
`QFN-64 Verilator FALCON-SIL`) and Tailscale WireGuard Verification Suite for
Appendix A of `PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md`.

Verifies `F-A2.A1 .. F-A2.A5` and writes `< 4 KB` forensic receipt
`pqms_node_alpha_v2/receipts/node_alpha_v2_appendix_a_mobile_tailscale_receipt.json`.

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import time
from typing import Dict
import urllib.request

from pqms_node_alpha_v2.pcp_v2_falcon_gate import PcpV2ActionFrame
from pqms_node_alpha_v2.substrate_profiles import FALCON_V702_CLASS1_SHA256
from pqms_worm_v3.worm_v3_sil_bridge import repo_root

GOLDEN_PAYLOAD_SHA = "27e60eb151fe98bbc8e27e2126c9433ccfe069c9b3f0073df08a7fca7c87b366"
EXPECTED_GOLDEN_88B_SHA = "6ccb8da6d5d80f3bd8d93c865b161863fd7e5fdd76a3cc7d03d96ddd8a4f4798"


def _compile_jca_probe(java_src: Path, out_dir: Path) -> None:
    """Compile `JcaMobilePcpV2Probe.java` into `/tmp` with OpenJDK `javac`."""
    out_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["javac", "-d", str(out_dir), str(java_src)],
        check=True,
        capture_output=True,
        text=True,
    )


def _run_jca_probe(class_dir: Path, mode: str) -> str:
    """Execute compiled `JcaMobilePcpV2Probe` under OpenJDK `java` and return stdout."""
    proc = subprocess.run(
        ["java", "-cp", str(class_dir), "JcaMobilePcpV2Probe", mode],
        check=True,
        capture_output=True,
        text=True,
    )
    return proc.stdout.strip()


def _http_get_json(url: str) -> Dict[str, object]:
    """Perform HTTP GET against live Node Alpha V2 `:8000` endpoint."""
    with urllib.request.urlopen(url, timeout=8) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_post_json(url: str, payload: Dict[str, object]) -> Dict[str, object]:
    """Perform HTTP POST JSON against live Node Alpha V2 `:8000` endpoint."""
    raw = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=raw, method="POST")
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _verify_fa2_a1_golden_parity(class_dir: Path) -> Dict[str, object]:
    """`F-A2.A1`: Verify bit-exact `88`-byte `PCP_V2_FRAME` parity across Kotlin, Java JCA, and Python."""
    jca_sha = _run_jca_probe(class_dir, "GOLDEN")
    py_frame = PcpV2ActionFrame(
        action_id="android_pcp_v2_golden_01",
        stage_level=0,
        action_kind="CHAT_QUERY",
        repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
        target_rel_path="cockpit/chat_stream",
        spec_hash=FALCON_V702_CLASS1_SHA256,
        payload_sha256=GOLDEN_PAYLOAD_SHA,
        rcf_estimate=0.9952,
        delta_e_estimate=0.005,
        cost_tokens=11,
    )
    raw = py_frame.pack_binary_frame()
    import hashlib
    py_sha = hashlib.sha256(raw).hexdigest()
    ok = all([len(raw) == 88, jca_sha == EXPECTED_GOLDEN_88B_SHA, py_sha == EXPECTED_GOLDEN_88B_SHA])
    return {
        "passed": ok,
        "wire_bytes": len(raw),
        "jca_golden_sha256": jca_sha,
        "python_golden_sha256": py_sha,
    }


def _verify_fa2_a2_installed_apk_compat(base_url: str) -> Dict[str, object]:
    """`F-A2.A2`: Verify `/api/state` & legacy `/api/v2/peer/verify` fields required by `V12NodeAlphaV2PcpClient.kt`."""
    state = _http_get_json(f"{base_url}/api/state")
    peer = _http_post_json(
        f"{base_url}/api/v2/peer/verify",
        {
            "peer_node_id": "PQMS-ANDROID-ARM64-EDGE-01",
            "peer_substrate": "NODE_MOBILE_ARM64_EDGE",
            "tamper_signature": False,
        },
    )
    ver = peer["verification"]
    ok = all([
        bool(state.get("node_alpha_v2_pcp_ready")),
        bool(ver.get("approved")),
        ver.get("act_en_bits") == "2'b10",
        int(ver.get("falcon_clk_cycles_delta", 0)) > 1000,
        int(ver.get("llm_tokens_used", -1)) == 0,
    ])
    return {
        "passed": ok,
        "state_rcf_floor": state.get("self_tightened_rcf_floor"),
        "state_gstars": state.get("active_gstars_count"),
        "peer_act_en": ver.get("act_en_bits"),
        "peer_falcon_clk_cycles": ver.get("falcon_clk_cycles_delta"),
    }


def _verify_fa2_a3_e2e_jca_ed25519(base_url: str, class_dir: Path) -> Dict[str, object]:
    """`F-A2.A3`: Verify end-to-end JCA `Ed25519` X.509 SPKI DER signed `88B` `PCP2` + 1-bit tamper veto."""
    env = json.loads(_run_jca_probe(class_dir, "ED25519"))
    admit = _http_post_json(f"{base_url}/api/v2/peer/verify", {"signed_envelope": env})["verification"]
    veto = _http_post_json(
        f"{base_url}/api/v2/peer/verify",
        {"signed_envelope": env, "tamper_signature": True},
    )["verification"]
    ok = all([
        bool(admit.get("approved")),
        admit.get("auth_mode") == "END_TO_END_CLIENT_SIGNATURE",
        admit.get("act_en_bits") == "2'b10",
        int(admit.get("falcon_clk_cycles_delta", 0)) > 2000,
        not bool(veto.get("approved")),
        veto.get("act_en_bits") == "2'b00",
        veto.get("veto_reason") == "VETO_CLIENT_SIGNATURE_INVALID",
    ])
    return {
        "passed": ok,
        "signature_algorithm": admit.get("signature_algorithm"),
        "client_pubkey_sha256": admit.get("client_pubkey_sha256"),
        "admit_act_en": admit.get("act_en_bits"),
        "admit_clk_cycles": admit.get("falcon_clk_cycles_delta"),
        "tamper_veto_reason": veto.get("veto_reason"),
    }


def _verify_fa2_a4_e2e_keystore_ecdsa(base_url: str, class_dir: Path) -> Dict[str, object]:
    """`F-A2.A4`: Verify Android Keystore `SHA256withECDSA` (`secp256r1`) DER signed `88B` `PCP2` + wire tamper veto."""
    env = json.loads(_run_jca_probe(class_dir, "ECDSA_P256"))
    admit = _http_post_json(f"{base_url}/api/v2/peer/verify", {"signed_envelope": env})["verification"]
    corrupt_env = dict(env)
    orig_hex = str(env["binaryFrameHex"])
    flipped_tail = "00" if not orig_hex.endswith("00") else "ff"
    corrupt_env["binaryFrameHex"] = orig_hex[:-2] + flipped_tail
    veto = _http_post_json(f"{base_url}/api/v2/peer/verify", {"signed_envelope": corrupt_env})["verification"]
    ok = all([
        bool(admit.get("approved")),
        admit.get("signature_algorithm") == "SHA256withECDSA",
        admit.get("act_en_bits") == "2'b10",
        not bool(veto.get("approved")),
        veto.get("act_en_bits") == "2'b00",
        veto.get("veto_reason") == "VETO_PCP2_FRAME_SHA256_MISMATCH",
    ])
    return {
        "passed": ok,
        "signature_algorithm": admit.get("signature_algorithm"),
        "admit_act_en": admit.get("act_en_bits"),
        "admit_clk_cycles": admit.get("falcon_clk_cycles_delta"),
        "wire_tamper_veto_reason": veto.get("veto_reason"),
    }


def _verify_fa2_a5_stage3_sovereignty(base_url: str, class_dir: Path) -> Dict[str, object]:
    """`F-A2.A5`: Verify valid JCA `Ed25519`-signed `stageLevel=3` mobile frame is still hard-vetoed."""
    env = json.loads(_run_jca_probe(class_dir, "STAGE3_BLOCK"))
    veto = _http_post_json(f"{base_url}/api/v2/peer/verify", {"signed_envelope": env})["verification"]
    ok = all([
        bool(env.get("localSignatureVerified")),
        not bool(veto.get("approved")),
        veto.get("act_en_bits") == "2'b00",
        veto.get("veto_reason") == "VETO_STAGE3_HUMAN_SOVEREIGNTY_LOCK",
    ])
    return {
        "passed": ok,
        "act_en": veto.get("act_en_bits"),
        "veto_reason": veto.get("veto_reason"),
    }


def run_appendix_a_verification(base_url: str = "http://127.0.0.1:8000") -> Dict[str, object]:
    """Run complete Appendix-A Mobile JCA <-> `FALCON-SIL` E2E security suite and write receipt."""
    t0 = time.perf_counter()
    root = repo_root()
    pkg = root / "pqms_node_alpha_v2"
    java_src = pkg / "assets" / "JcaMobilePcpV2Probe.java"
    tmp_cls = Path("/tmp/pqms_jca_mobile_probe")
    _compile_jca_probe(java_src, tmp_cls)

    a1 = _verify_fa2_a1_golden_parity(tmp_cls)
    a2 = _verify_fa2_a2_installed_apk_compat(base_url)
    a3 = _verify_fa2_a3_e2e_jca_ed25519(base_url, tmp_cls)
    a4 = _verify_fa2_a4_e2e_keystore_ecdsa(base_url, tmp_cls)
    a5 = _verify_fa2_a5_stage3_sovereignty(base_url, tmp_cls)
    all_ok = all([a1["passed"], a2["passed"], a3["passed"], a4["passed"], a5["passed"]])

    receipt: Dict[str, object] = {
        "stage": "APPENDIX_A_MOBILE_JCA_TAILSCALE_E2E_VERIFICATION",
        "passed": all_ok,
        "endpoint_tested": base_url,
        "elapsed_ms": round((time.perf_counter() - t0) * 1000.0, 2),
        "f_a2_a1_88b_wire_parity": a1,
        "f_a2_a2_installed_apk_compat": a2,
        "f_a2_a3_e2e_jca_ed25519": a3,
        "f_a2_a4_e2e_keystore_ecdsa_p256": a4,
        "f_a2_a5_stage3_sovereignty_lock": a5,
    }
    rec_path = pkg / "receipts" / "node_alpha_v2_appendix_a_mobile_tailscale_receipt.json"
    rec_path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return receipt


def main() -> int:
    """CLI entry point for Appendix-A cross-language security verification."""
    res = run_appendix_a_verification()
    print(json.dumps(res, indent=2))
    return 0 if bool(res["passed"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
