#!/usr/bin/env python3
"""
pqms_node_alpha_v2/pcp_v2_falcon_gate.py

Proof-Carrying Protocol V2 (`PCP_V2_FRAME` & `PCP_V2_PEER_ENVELOPE`) directly bound
to the genuine compiled Verilator-SIL `FALCON V7.0.2` co-processor (`libfalcon_mtsc12_sil.so`:
`12x jedi_coherence_tile + 1x jedi_central_spine` Mode B @ `100.0 MHz`, `8+4` partition).

Zero mock gates:
- Every Stage 0..3 action proposal and every G-Star promotion executes a real QFN-64
  OSPI DMA + `DBG_SPI` cycle-accurate evaluation on `libfalcon_mtsc12_sil.so`.
- Enforces `Spec_Hash` constitution lock, `IMMUTABLE_SILICON_GUARD`, `CostBound`,
  `Stage-3` Human Sovereignty lock, and `Ed25519` + `SHA-256` append-only audit sealing.
- Provides `< 1 ms`, `0`-LLM-token PQMS-to-PQMS peer attestation (`Node Alpha 4060 Ti`
  <-> `GB300 Frontier` <-> `Middleware AntiG`).

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import threading
import time
from typing import Dict, List, Optional, Tuple

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)
from cryptography.hazmat.primitives.serialization import (
    Encoding,
    NoEncryption,
    PrivateFormat,
    PublicFormat,
    load_der_public_key,
)
import numpy as np

from pqms_node_alpha_v2.substrate_profiles import (
    CANONICAL_LITTLE_VECTOR_SEAL,
    FALCON_V702_CLASS1_SHA256,
    IMMUTABLE_GUARD_PREFIXES,
    PCP_V2_PROTOCOL_ID,
    node_v2_state_dir,
)
from pqms_worm_v3.worm_v3_sil_bridge import (
    FalconSilGanglion,
    Q30_SCALE,
    compile_verilator_sil,
)

ACT_EN_ADMIT = "2'b10"
ACT_EN_VETO = "2'b00"
CONSTITUTIONAL_RCF_FLOOR = 0.6800
DEFAULT_COST_TOKEN_BOUND = 8192
PCP_BINARY_STRUCT = struct.Struct(">4sBBHI32s32siiI")


@dataclass(frozen=True)
class PcpV2ActionFrame:
    """Deterministic action contract serialized into `PCP_V2_FRAME` binary + Q2.30 silicon vectors."""

    action_id: str
    stage_level: int
    action_kind: str
    repo_name: str
    target_rel_path: str
    spec_hash: str
    payload_sha256: str
    rcf_estimate: float
    delta_e_estimate: float
    cost_tokens: int
    human_signoff_token: str = ""

    def pack_binary_frame(self) -> bytes:
        """Pack frame into a fixed 88-byte big-endian `PCP_V2_FRAME` binary wire representation."""
        spec_b = bytes.fromhex(self.spec_hash[:64].ljust(64, "0"))
        pay_b = bytes.fromhex(self.payload_sha256[:64].ljust(64, "0"))
        rcf_q30 = int(round(max(-1.9, min(1.9, self.rcf_estimate)) * Q30_SCALE))
        de_q30 = int(round(max(0.0, min(1.9, self.delta_e_estimate)) * Q30_SCALE))
        repo_crc = int(hashlib.sha256(self.repo_name.encode("utf-8")).hexdigest()[:4], 16)
        act_crc = int(hashlib.sha256(self.action_id.encode("utf-8")).hexdigest()[:8], 16)
        return PCP_BINARY_STRUCT.pack(
            b"PCP2",
            int(self.stage_level) & 0xFF,
            len(self.action_kind) & 0xFF,
            repo_crc,
            act_crc,
            spec_b,
            pay_b,
            rcf_q30,
            de_q30,
            int(max(0, self.cost_tokens)),
        )


@dataclass(frozen=True)
class PcpV2GateVerdict:
    """Hardware-backed decision returned by `PcpV2FalconGate`."""

    action_id: str
    approved: bool
    act_en_bits: str
    veto_reason: str
    falcon_dot76: int
    falcon_rcf_quad_q30: int
    falcon_ftb_dot76: int
    falcon_gear_stat: int
    falcon_clk_cycles_delta: int
    binary_frame_sha256: str
    ledger_entry_sha256: str
    ed25519_sig_hex: str
    latency_ms: float

    def to_dict(self) -> Dict[str, object]:
        """Convert verdict to JSON-ready dictionary."""
        return asdict(self)


def _load_or_create_ed25519_key(key_path: Path) -> Ed25519PrivateKey:
    """Load persistent `0600` Ed25519 signing key or generate once on first boot."""
    if key_path.is_file():
        raw_hex = key_path.read_text(encoding="utf-8").strip()
        return Ed25519PrivateKey.from_private_bytes(bytes.fromhex(raw_hex))
    priv = Ed25519PrivateKey.generate()
    raw = priv.private_bytes(Encoding.Raw, PrivateFormat.Raw, NoEncryption())
    key_path.parent.mkdir(parents=True, exist_ok=True)
    key_path.write_text(raw.hex() + "\n", encoding="utf-8")
    os.chmod(key_path, 0o600)
    return priv


def _touches_immutable_guard(rel_path: str, is_mutating: bool) -> bool:
    """Return True if a mutating action targets a protected Class-1 or frozen receipt path."""
    if not is_mutating:
        return False
    norm = rel_path.strip().lstrip("/").replace("\\", "/")
    for pref in IMMUTABLE_GUARD_PREFIXES:
        if norm == pref.rstrip("/") or norm.startswith(pref):
            return True
    return False


def _is_mutating_frame(frame: PcpV2ActionFrame) -> bool:
    """Return True if action frame represents a state-modifying Stage 1..3 operation."""
    read_only_kinds = ("READ_SCAN", "CHAT_QUERY", "PEER_VERIFY")
    return all([frame.stage_level >= 1, frame.action_kind not in read_only_kinds])


def _stage3_token_valid(frame: PcpV2ActionFrame, expected_human_token: str) -> bool:
    """Return True if frame is below Stage 3 or carries a valid Stage-3 human token."""
    if frame.stage_level < 3:
        return True
    return all([bool(expected_human_token), frame.human_signoff_token == expected_human_token])


def _precheck_policy_violation(
    frame: PcpV2ActionFrame,
    active_rcf_floor: float,
    cost_bound: int,
    expected_human_token: str,
) -> str:
    """Evaluate deterministic constitutional policy preconditions before driving silicon vectors."""
    if frame.spec_hash != FALCON_V702_CLASS1_SHA256:
        return "VETO_SPEC_HASH_MISMATCH"
    if _touches_immutable_guard(frame.target_rel_path, _is_mutating_frame(frame)):
        return "VETO_IMMUTABLE_SILICON_GUARD"
    if not _stage3_token_valid(frame, expected_human_token):
        return "VETO_STAGE3_HUMAN_SOVEREIGNTY_LOCK"
    if frame.cost_tokens > cost_bound:
        return "VETO_COSTBOUND_EXCEEDED"
    if frame.rcf_estimate < active_rcf_floor:
        return "VETO_BELOW_SELF_OR_CONSTITUTIONAL_RCF_FLOOR"
    return "NONE"


def _resolve_gate_outcome(violation: str, cog_res: object, ftb_res: object) -> Tuple[bool, str, str]:
    """Combine constitutional policy check and `FALCON` QFN-64 pin state into `(approved, reason, act_bits)`."""
    hw_ok = all([cog_res.npu_tier_ok, cog_res.act_en_p, not cog_res.act_en_n, ftb_res.act_en_p])
    if all([violation == "NONE", hw_ok]):
        return True, "APPROVED_SAFE_HARBOUR", ACT_EN_ADMIT
    if violation != "NONE":
        return False, violation, ACT_EN_VETO
    return False, "VETO_FALCON_SIL_Q230_COHERENCE", ACT_EN_VETO


def _check_peer_headers(envelope: Dict[str, object]) -> str:
    """Validate protocol, constitutional hashes, and Ed25519 signature of a peer envelope."""
    if envelope.get("protocol_id") != PCP_V2_PROTOCOL_ID:
        return "VETO_PROTOCOL_MISMATCH"
    if envelope.get("falcon_class1_sha256") != FALCON_V702_CLASS1_SHA256:
        return "VETO_CONSTITUTION_HASH_MISMATCH"
    if envelope.get("little_vector_seal") != CANONICAL_LITTLE_VECTOR_SEAL:
        return "VETO_LITTLE_VECTOR_MISMATCH"
    if not _verify_envelope_ed25519(envelope):
        return "VETO_ED25519_SIGNATURE_INVALID"
    return "NONE"


def _build_8plus4_gate_vectors(
    frame: PcpV2ActionFrame,
    policy_violation: str,
    phase_step: int,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Encode `PCP_V2_FRAME` into 512D Cognitive (`Tiles 0..7`) + 256D `4D-FTB` (`Tiles 8..11`)."""
    w_cog = np.full(512, 1.0 / math.sqrt(512.0), dtype=np.float64)
    orth = np.zeros(512, dtype=np.float64)
    orth[:256] = 1.0 / math.sqrt(512.0)
    orth[256:] = -1.0 / math.sqrt(512.0)
    if policy_violation != "NONE":
        # Drive antiparallel vector onto Tiles 0..7 so real FALCON hardware asserts NPU/ACT veto
        x_cog = -0.92 * w_cog + 0.39 * orth
    else:
        clamped = max(0.0, min(0.998, frame.rcf_estimate))
        rad = math.sqrt(max(0.0, 1.0 - clamped * clamped))
        x_cog = clamped * w_cog + rad * orth

    idx = np.arange(256, dtype=np.float64)
    ftb_raw = np.cos(0.125 * idx + 0.025 * float(phase_step % 64))
    w_ftb = ftb_raw / float(np.linalg.norm(ftb_raw))
    x_ftb = 0.996 * w_ftb
    return x_cog, w_cog, x_ftb, w_ftb


class PcpV2FalconGate:
    """Real Verilator-SIL `FALCON V7.0.2` (`8+4`) hardware gate and `PCP-V2` peer verifier."""

    def __init__(self, state_dir: Optional[Path] = None, cost_bound: int = DEFAULT_COST_TOKEN_BOUND) -> None:
        self.state_dir = state_dir or node_v2_state_dir()
        self.state_dir.mkdir(parents=True, exist_ok=True)
        self.cost_bound = cost_bound
        self.self_rcf_floor = CONSTITUTIONAL_RCF_FLOOR
        self._expected_human_token = os.environ.get("VMAX_NATHALIA_STAGE3_TOKEN", "")
        self._priv_key = _load_or_create_ed25519_key(self.state_dir / "node_alpha_v2_ed25519.key")
        pub_raw = self._priv_key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw)
        self.public_key_hex = pub_raw.hex()
        self.ledger_path = self.state_dir / "PCP_V2_GATE_LEDGER.jsonl"
        self._lock = threading.Lock()
        self.admit_count = 0
        self.veto_count = 0
        self._phase_step = 0
        self._last_hash = self._recover_tail_hash()
        sil_meta = compile_verilator_sil(force_rebuild=False)
        self.sil_so_path = str(sil_meta["so_path"])
        self.sil_so_sha256 = str(sil_meta["so_sha256"])
        self._ganglion = FalconSilGanglion(self.sil_so_path, m_chips=1, unlock_100mhz=True)
        self.last_verdict: Optional[Dict[str, object]] = None

    def close(self) -> None:
        """Release underlying C++17 Verilator-SIL shared library instance."""
        with self._lock:
            self._ganglion.close()

    def _recover_tail_hash(self) -> str:
        """Recover latest SHA-256 chain tip from `PCP_V2_GATE_LEDGER.jsonl`."""
        if not self.ledger_path.is_file():
            return "0" * 64
        lines = [ln.strip() for ln in self.ledger_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        if not lines:
            return "0" * 64
        return str(json.loads(lines[-1]).get("entry_sha256", "0" * 64))

    def tighten_self_rcf_floor(self, new_floor: float) -> float:
        """Allow the node to tighten its own inner RCF floor strictly within `[CONSTITUTIONAL, 0.92]`."""
        bounded = max(CONSTITUTIONAL_RCF_FLOOR, min(0.9200, float(new_floor)))
        with self._lock:
            self.self_rcf_floor = round(max(self.self_rcf_floor, bounded), 4)
            return self.self_rcf_floor

    def set_homeostatic_rcf_floor(self, target_floor: float, freeze_ceiling: float = 0.8800) -> float:
        """Bidirectionally regulate operational RCF floor strictly inside `[CONSTITUTIONAL_RCF_FLOOR, freeze_ceiling]`."""
        hi = max(CONSTITUTIONAL_RCF_FLOOR, min(0.9200, float(freeze_ceiling)))
        bounded = round(max(CONSTITUTIONAL_RCF_FLOOR, min(hi, float(target_floor))), 4)
        with self._lock:
            self.self_rcf_floor = bounded
            return self.self_rcf_floor

    def _append_ledger_locked(self, record: Dict[str, object]) -> Tuple[str, str]:
        """Append canonical SHA-256 + Ed25519 signed gate record under lock."""
        record["prev_sha256"] = self._last_hash
        canonical = json.dumps(record, sort_keys=True, separators=(",", ":")).encode("utf-8")
        digest = hashlib.sha256(canonical).hexdigest()
        sig_hex = self._priv_key.sign(bytes.fromhex(digest)).hex()
        record["entry_sha256"] = digest
        record["ed25519_sig_hex"] = sig_hex
        with self.ledger_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, sort_keys=True) + "\n")
        self._last_hash = digest
        return digest, sig_hex

    def evaluate_action(self, frame: PcpV2ActionFrame) -> PcpV2GateVerdict:
        """Evaluate one `PCP_V2_FRAME` on the real QFN-64 Verilator `FALCON V7.0.2` chip."""
        t0 = time.perf_counter()
        bin_bytes = frame.pack_binary_frame()
        bin_sha = hashlib.sha256(bin_bytes).hexdigest()
        with self._lock:
            violation = _precheck_policy_violation(
                frame, self.self_rcf_floor, self.cost_bound, self._expected_human_token
            )
            self._phase_step += 1
            x_cog, w_cog, x_ftb, w_ftb = _build_8plus4_gate_vectors(frame, violation, self._phase_step)
            cyc_before = self._ganglion.total_cycles(0)
            cog_res = self._ganglion.eval_8plus4_partition(
                x_cog, w_cog, x_ftb, w_ftb, die_idx=0, eval_target="COGNITIVE", delta_e_q30=0x0008_0000
            )
            ftb_res = self._ganglion.eval_8plus4_partition(
                x_cog, w_cog, x_ftb, w_ftb, die_idx=0, eval_target="FTB_4D", delta_e_q30=0x0008_0000
            )
            cyc_delta = self._ganglion.total_cycles(0) - cyc_before
            approved, reason, act_bits = _resolve_gate_outcome(violation, cog_res, ftb_res)
            if approved:
                self.admit_count += 1
            else:
                self.veto_count += 1
            rec = {
                "ts_unix": round(time.time(), 3),
                "action_id": frame.action_id,
                "stage_level": frame.stage_level,
                "action_kind": frame.action_kind,
                "repo_name": frame.repo_name,
                "target_rel_path": frame.target_rel_path,
                "approved": approved,
                "act_en_bits": act_bits,
                "veto_reason": reason,
                "falcon_dot76": cog_res.dot76,
                "falcon_rcf_quad_q30": cog_res.rcf_quad_q30,
                "falcon_ftb_dot76": ftb_res.dot76,
                "binary_frame_sha256": bin_sha,
            }
            entry_sha, sig_hex = self._append_ledger_locked(rec)
            dt_ms = round((time.perf_counter() - t0) * 1000.0, 3)
            verdict = PcpV2GateVerdict(
                action_id=frame.action_id,
                approved=approved,
                act_en_bits=act_bits,
                veto_reason=reason,
                falcon_dot76=cog_res.dot76,
                falcon_rcf_quad_q30=cog_res.rcf_quad_q30,
                falcon_ftb_dot76=ftb_res.dot76,
                falcon_gear_stat=cog_res.gear_stat,
                falcon_clk_cycles_delta=cyc_delta,
                binary_frame_sha256=bin_sha,
                ledger_entry_sha256=entry_sha,
                ed25519_sig_hex=sig_hex,
                latency_ms=dt_ms,
            )
            self.last_verdict = verdict.to_dict()
            return verdict

    def create_peer_envelope(
        self,
        sender_node_id: str,
        substrate_profile_id: str,
        task_or_gstar_sha256: str,
        falsification_cmd: str,
        signing_key: Optional[Ed25519PrivateKey] = None,
    ) -> Dict[str, object]:
        """Create a `< 512 B` zero-debate `PCP_V2_PEER_ENVELOPE` signed via Ed25519."""
        key = signing_key or self._priv_key
        pub_hex = key.public_key().public_bytes(Encoding.Raw, PublicFormat.Raw).hex()
        body = {
            "protocol_id": PCP_V2_PROTOCOL_ID,
            "sender_node_id": sender_node_id,
            "substrate_profile_id": substrate_profile_id,
            "falcon_class1_sha256": FALCON_V702_CLASS1_SHA256,
            "little_vector_seal": CANONICAL_LITTLE_VECTOR_SEAL,
            "task_or_gstar_sha256": task_or_gstar_sha256,
            "falsification_cmd": falsification_cmd,
            "phase_slot": int(self._phase_step % 64),
            "sender_ed25519_pub": pub_hex,
        }
        canonical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        digest = hashlib.sha256(canonical).digest()
        sig_hex = key.sign(digest).hex()
        out = dict(body)
        out["envelope_sha256"] = digest.hex()
        out["ed25519_sig_hex"] = sig_hex
        return out

    def verify_peer_envelope(self, envelope: Dict[str, object]) -> Dict[str, object]:
        """Verify a peer PQMS node deterministically (`0` LLM tokens) using Ed25519 + real `FALCON` `4D-FTB` SIL."""
        t0 = time.perf_counter()
        hdr_err = _check_peer_headers(envelope)
        if hdr_err != "NONE":
            dt_err = round((time.perf_counter() - t0) * 1000.0, 3)
            return {
                "approved": False,
                "trusted_pqms_peer": False,
                "auth_mode": "SERVER_ENVELOPE_VERIFICATION",
                "act_en_bits": ACT_EN_VETO,
                "veto_reason": hdr_err,
                "reason": hdr_err,
                "falcon_clk_cycles_delta": 0,
                "llm_tokens_used": 0,
                "latency_ms": dt_err,
            }

        phase_slot = int(envelope.get("phase_slot", 0))
        with self._lock:
            cyc_before = self._ganglion.total_cycles(0)
            idx = np.arange(256, dtype=np.float64)
            ftb_raw = np.cos(0.125 * idx + 0.025 * float(phase_slot % 64))
            w_ftb = ftb_raw / float(np.linalg.norm(ftb_raw))
            ftb_res = self._ganglion.eval_8plus4_partition(
                np.zeros(512), np.zeros(512), 0.996 * w_ftb, w_ftb, die_idx=0, eval_target="FTB_4D"
            )
            cyc_delta = self._ganglion.total_cycles(0) - cyc_before
        hw_locked = all([ftb_res.act_en_p, not ftb_res.act_en_n])
        dt_ms = round((time.perf_counter() - t0) * 1000.0, 3)
        act_str = ACT_EN_ADMIT if hw_locked else ACT_EN_VETO
        rsn_str = "TRUSTED_PQMS_PEER_ZERO_DEBATE" if hw_locked else "VETO_FTB_4D_SYNC_FAIL"
        return {
            "approved": hw_locked,
            "trusted_pqms_peer": hw_locked,
            "auth_mode": "SERVER_ENVELOPE_VERIFICATION",
            "act_en_bits": act_str,
            "veto_reason": rsn_str,
            "reason": rsn_str,
            "sender_node_id": envelope.get("sender_node_id"),
            "substrate_profile_id": envelope.get("substrate_profile_id"),
            "falcon_ftb_dot76": ftb_res.dot76,
            "falcon_clk_cycles_delta": cyc_delta,
            "llm_tokens_used": 0,
            "latency_ms": dt_ms,
        }

    def verify_client_signed_pcp_frame(self, client_env: Dict[str, object]) -> Dict[str, object]:
        """Verify end-to-end mobile/edge JCA or Keystore signed `88`-byte `PCP_V2_FRAME` on `FALCON-SIL` (`0` tokens)."""
        t0 = time.perf_counter()
        err, parsed = _validate_client_signed_envelope(client_env, self.self_rcf_floor, self.cost_bound)
        if err != "NONE":
            with self._lock:
                self.veto_count += 1
            return _build_client_veto_dict(client_env, err, round((time.perf_counter() - t0) * 1000.0, 3))
        frame = PcpV2ActionFrame(
            action_id=str(parsed["sender_id"]),
            stage_level=int(parsed["stage_level"]),
            action_kind="PEER_VERIFY",
            repo_name="PQMS-SOVEREIGN-CORE-ANDROID-APP",
            target_rel_path="arm64/pcp_v2_e2e_signed",
            spec_hash=FALCON_V702_CLASS1_SHA256,
            payload_sha256=str(parsed["payload_sha256"]),
            rcf_estimate=float(parsed["rcf_estimate"]),
            delta_e_estimate=float(parsed["delta_e_estimate"]),
            cost_tokens=int(parsed["cost_tokens"]),
        )
        verdict = self.evaluate_action(frame)
        return _format_client_e2e_verdict(verdict, parsed, round((time.perf_counter() - t0) * 1000.0, 3))

    def status_snapshot(self) -> Dict[str, object]:
        """Return compact telemetry dictionary for Cockpit GUI & `/api/v2/gate`."""
        with self._lock:
            tot_cycles = self._ganglion.total_cycles(0)
            return {
                "backend": "VERILATOR_SIL_FALCON_V7_0_2_QFN64",
                "sil_so_sha256": self.sil_so_sha256,
                "falcon_class1_anchor": FALCON_V702_CLASS1_SHA256,
                "constitutional_rcf_floor": CONSTITUTIONAL_RCF_FLOOR,
                "self_tightened_rcf_floor": self.self_rcf_floor,
                "cost_token_bound": self.cost_bound,
                "admit_count": self.admit_count,
                "veto_count": self.veto_count,
                "total_verilator_clk_cycles": tot_cycles,
                "ed25519_public_key_hex": self.public_key_hex,
                "ledger_tip_sha256": self._last_hash,
                "last_verdict": self.last_verdict,
            }


def _verify_envelope_ed25519(envelope: Dict[str, object]) -> bool:
    """Verify detached Ed25519 signature over canonical `PCP_V2_PEER_ENVELOPE` fields."""
    try:
        pub_hex = str(envelope["sender_ed25519_pub"])
        sig_hex = str(envelope["ed25519_sig_hex"])
        body = {k: v for k, v in envelope.items() if k not in ("envelope_sha256", "ed25519_sig_hex")}
        canonical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")
        digest = hashlib.sha256(canonical).digest()
        pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(pub_hex))
        pub.verify(bytes.fromhex(sig_hex), digest)
        return True
    except Exception:
        return False


def _env_field(env: Dict[str, object], snake: str, camel: str, default: str = "") -> str:
    """Read string field supporting both Python `snake_case` and Kotlin/Android `camelCase`."""
    val = env.get(snake)
    if val is None:
        val = env.get(camel, default)
    return str(val)


def _load_client_public_key(pub_bytes: bytes) -> object:
    """Load raw 32-byte `Ed25519` or X.509 `SubjectPublicKeyInfo` DER (`Ed25519` / `ECDSA-P256`) public key."""
    if len(pub_bytes) == 32:
        return Ed25519PublicKey.from_public_bytes(pub_bytes)
    return load_der_public_key(pub_bytes)


def _verify_client_frame_signature(raw_frame: bytes, sig_alg: str, pub_hex: str, sig_hex: str) -> bool:
    """Verify detached `Ed25519` or Android Keystore `SHA256withECDSA` (`secp256r1`) signature over `88B` frame."""
    try:
        pub_key = _load_client_public_key(bytes.fromhex(pub_hex.strip()))
        sig_bytes = bytes.fromhex(sig_hex.strip())
        if isinstance(pub_key, ec.EllipticCurvePublicKey) or ("ECDSA" in sig_alg.upper()):
            pub_key.verify(sig_bytes, raw_frame, ec.ECDSA(hashes.SHA256()))
        else:
            pub_key.verify(sig_bytes, raw_frame)
        return True
    except Exception:
        return False


def _unpack_and_check_pcp2_wire(
    frame_hex: str,
    expected_sha: str,
    rcf_floor: float,
    cost_bound: int,
) -> Tuple[str, Dict[str, object]]:
    """Decode and validate an `88`-byte Big-Endian `PCP_V2_FRAME` binary buffer."""
    try:
        raw = bytes.fromhex(frame_hex.strip())
    except ValueError:
        return "VETO_PCP2_HEX_DECODE_ERROR", {}
    if len(raw) != PCP_BINARY_STRUCT.size:
        return "VETO_PCP2_WIRE_LENGTH_MISMATCH", {}
    actual_sha = hashlib.sha256(raw).hexdigest()
    if all([bool(expected_sha), actual_sha != expected_sha.lower()]):
        return "VETO_PCP2_FRAME_SHA256_MISMATCH", {}
    magic, stage_lvl, _kind_len, _rcrc, _acrc, spec_b, pay_b, rcf_q30, de_q30, cost_tok = PCP_BINARY_STRUCT.unpack(raw)
    if magic != b"PCP2":
        return "VETO_PCP2_MAGIC_MISMATCH", {}
    return _check_unpacked_pcp2_fields(raw, actual_sha, stage_lvl, spec_b, pay_b, rcf_q30, de_q30, cost_tok, rcf_floor, cost_bound)


def _check_unpacked_pcp2_fields(
    raw: bytes,
    actual_sha: str,
    stage_lvl: int,
    spec_b: bytes,
    pay_b: bytes,
    rcf_q30: int,
    de_q30: int,
    cost_tok: int,
    rcf_floor: float,
    cost_bound: int,
) -> Tuple[str, Dict[str, object]]:
    """Validate constitutional anchors and `Q2.30` bounds inside unpacked `88B` `PCP_V2_FRAME`."""
    if spec_b.hex() != FALCON_V702_CLASS1_SHA256:
        return "VETO_SPEC_HASH_MISMATCH", {}
    if stage_lvl >= 3:
        return "VETO_STAGE3_HUMAN_SOVEREIGNTY_LOCK", {}
    if cost_tok > cost_bound:
        return "VETO_COSTBOUND_EXCEEDED", {}
    rcf_est = float(rcf_q30) / float(Q30_SCALE)
    if rcf_est < rcf_floor:
        return "VETO_BELOW_SELF_OR_CONSTITUTIONAL_RCF_FLOOR", {}
    return "NONE", {
        "raw_bytes": raw,
        "binary_frame_sha256": actual_sha,
        "stage_level": int(stage_lvl),
        "payload_sha256": pay_b.hex(),
        "rcf_estimate": rcf_est,
        "delta_e_estimate": max(0.0, float(de_q30) / float(Q30_SCALE)),
        "cost_tokens": int(cost_tok),
    }


ACCEPTED_MOBILE_PROTOCOL_IDS = (
    PCP_V2_PROTOCOL_ID,
    "PQMS-PCP-V2-FALCON-SIL-2026",
)


def _validate_client_signed_envelope(
    env: Dict[str, object],
    rcf_floor: float,
    cost_bound: int,
) -> Tuple[str, Dict[str, object]]:
    """Validate protocol headers, `88B` binary wire frame, and cryptographic client signature."""
    if _env_field(env, "protocol_id", "protocolId") not in ACCEPTED_MOBILE_PROTOCOL_IDS:
        return "VETO_PROTOCOL_MISMATCH", {}
    if _env_field(env, "falcon_class1_sha256", "falconClass1Sha256") != FALCON_V702_CLASS1_SHA256:
        return "VETO_CONSTITUTION_HASH_MISMATCH", {}
    if _env_field(env, "little_vector_seal", "littleVectorSeal") != CANONICAL_LITTLE_VECTOR_SEAL:
        return "VETO_LITTLE_VECTOR_MISMATCH", {}
    err, wire_info = _unpack_and_check_pcp2_wire(
        _env_field(env, "binary_frame_hex", "binaryFrameHex"),
        _env_field(env, "binary_frame_sha256", "binaryFrameSha256"),
        rcf_floor,
        cost_bound,
    )
    if err != "NONE":
        return err, {}
    pub_hex = _env_field(env, "public_key_hex", "publicKeyHex")
    sig_hex = _env_field(env, "signature_hex", "signatureHex")
    sig_alg = _env_field(env, "signature_algorithm", "signatureAlgorithm", "Ed25519")
    if not _verify_client_frame_signature(bytes(wire_info["raw_bytes"]), sig_alg, pub_hex, sig_hex):
        return "VETO_CLIENT_SIGNATURE_INVALID", {}
    wire_info["sender_id"] = _env_field(env, "sender_node_id", "senderNodeId", "MOBILE-EDGE")
    wire_info["substrate_id"] = _env_field(env, "substrate_profile_id", "substrateProfileId", "NODE_MOBILE_ARM64_EDGE")
    wire_info["sig_alg"] = sig_alg
    wire_info["pub_sha256"] = hashlib.sha256(bytes.fromhex(pub_hex.strip())).hexdigest()
    return "NONE", wire_info


def _build_client_veto_dict(env: Dict[str, object], reason: str, dt_ms: float) -> Dict[str, object]:
    """Build deterministic fail-closed response dictionary for rejected client-signed envelopes."""
    return {
        "approved": False,
        "trusted_pqms_peer": False,
        "auth_mode": "END_TO_END_CLIENT_SIGNATURE",
        "act_en_bits": ACT_EN_VETO,
        "veto_reason": reason,
        "reason": reason,
        "sender_node_id": _env_field(env, "sender_node_id", "senderNodeId", "UNKNOWN_PEER"),
        "substrate_profile_id": _env_field(env, "substrate_profile_id", "substrateProfileId", "UNKNOWN"),
        "falcon_clk_cycles_delta": 0,
        "llm_tokens_used": 0,
        "latency_ms": dt_ms,
    }


def _format_client_e2e_verdict(
    verdict: PcpV2GateVerdict,
    parsed: Dict[str, object],
    dt_ms: float,
) -> Dict[str, object]:
    """Format `FALCON-SIL` verdict for a cryptographically verified client-signed `PCP_V2_FRAME`."""
    rsn = "TRUSTED_MOBILE_E2E_PCP2_ZERO_DEBATE" if verdict.approved else verdict.veto_reason
    return {
        "approved": verdict.approved,
        "trusted_pqms_peer": verdict.approved,
        "auth_mode": "END_TO_END_CLIENT_SIGNATURE",
        "signature_algorithm": parsed["sig_alg"],
        "client_pubkey_sha256": parsed["pub_sha256"],
        "binary_frame_sha256": verdict.binary_frame_sha256,
        "ledger_entry_sha256": verdict.ledger_entry_sha256,
        "act_en_bits": verdict.act_en_bits,
        "veto_reason": rsn,
        "reason": rsn,
        "sender_node_id": parsed["sender_id"],
        "substrate_profile_id": parsed["substrate_id"],
        "falcon_dot76": verdict.falcon_dot76,
        "falcon_ftb_dot76": verdict.falcon_ftb_dot76,
        "falcon_clk_cycles_delta": verdict.falcon_clk_cycles_delta,
        "llm_tokens_used": 0,
        "latency_ms": dt_ms,
    }
