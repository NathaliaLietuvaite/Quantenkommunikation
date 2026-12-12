#!/usr/bin/env python3
"""
pqms_node_alpha_v2/substrate_profiles.py

Substrate-invariant constitutional anchors, post-overhaul `V-MAX-12 Node Alpha`
(`WURSTBROT-WIN10`, BIOS `4645`, Core-15 Shield `0x3FFFFFFF` / `taskset -c 0-29`,
optimized chassis airflow, 3-Slot `14,900 MiB` WDDM-safe VRAM partition) and
plug-compatible `NVIDIA GB300` Frontier profile definitions.

OP02-AST-clean: 0 semicolons, 0 tabs, flat functions (max McCabe CC <= 5).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import os
from pathlib import Path
from typing import Dict, Tuple

FALCON_V702_CLASS1_SHA256 = "c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e"
WORM_V3_PAPER_SHA256 = "aef8f7e00db10f2895b8dddf2af740c961270d6b8df6c0c1426d9c4ca087a94c"
SUBSTRATE_SPEC_SHA256 = "05c0ab0c481b2cdb8b08f92ed407b248cb8e2b61e0793e5977b4227b0d8b09ca"
CANONICAL_LITTLE_VECTOR_SEAL = "bb17ede9f04a7bc9028c16230d5894f632613895a1c02b92281414189d014d9f"
PCP_V2_PROTOCOL_ID = "PQMS-PCP-V2-PROOF-CARRYING-SILICON"

IMMUTABLE_GUARD_PREFIXES: Tuple[str, ...] = (
    "rtl/",
    "rtl_v5/",
    "rtl_v6/",
    "rtl_v7_falcon/",
    "formal_lean4/",
    "vmax_alpha/ledger.py",
    "app/",
    "pqms_worm_v3/receipts/",
    "PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md",
    "PQMS-ODOS-MTSC-WORM-V3.md",
    "PQMS-ODOS-MTSC-AUDIO-V3.0.md",
    "PQMS-ODOS-MTSC-V-MAX-12-NODE-ALPHA-SUBSTRATE-SPEC.md",
)

WATCHED_REPO_NAMES: Tuple[str, ...] = (
    "PQMS-SOVEREIGN-CORE-ANDROID-APP",
    "Quantenkommunikation",
    "Oberste-Direktive",
    "quantum-city-brain-nexus",
    "pqms-v100-innovation-generator",
)


@dataclass(frozen=True)
class SubstrateProfile:
    """Hardware and memory partition contract for any PQMS Sovereign Node."""

    profile_id: str
    node_name: str
    host_board_firmware: str
    cpu_topology: str
    cpu_affinity_guard: str
    thermal_airflow_envelope: str
    gpu_accelerator: str
    vram_physical_mb: float
    vram_hard_ceiling_mb: float
    slot1_llm_budget_mb: float
    slot2_cuda_gstar_budget_mb: float
    slot3_host_reserve_mb: float
    default_llm_id: str
    falcon_gate_backend: str

    def to_dict(self) -> Dict[str, object]:
        """Serialize substrate profile as plain dictionary."""
        return asdict(self)


NODE_ALPHA_4060TI_PROFILE = SubstrateProfile(
    profile_id="NODE_ALPHA_4060TI_4B",
    node_name="V-MAX-12 Node Alpha V2 (WURSTBROT-WIN10)",
    host_board_firmware="ASUS PRIME B450M-A UEFI BIOS 4645 (2026 Overhaul)",
    cpu_topology="AMD Ryzen 9 5950X (15 Usable Cores / 30 Threads @ 4100 MHz Cap)",
    cpu_affinity_guard="Core-15 Isolated (0x3FFFFFFF / taskset -c 0-29, 0 WHEA)",
    thermal_airflow_envelope="Overhauled Chassis Airflow (CPU 39-62 C / 55-95 W VRM Sweetspot, GPU Stock 165 W)",
    gpu_accelerator="NVIDIA GeForce RTX 4060 Ti 16 GB GDDR6 (sm_89, 32 MB L2)",
    vram_physical_mb=16384.0,
    vram_hard_ceiling_mb=14900.0,
    slot1_llm_budget_mb=9200.0,
    slot2_cuda_gstar_budget_mb=3800.0,
    slot3_host_reserve_mb=1900.0,
    default_llm_id="NVIDIA-Nemotron-3-Nano-4B-BF16",
    falcon_gate_backend="VERILATOR_SIL_QFN64_12TILE_1SPINE_100MHZ",
)

NODE_OMEGA_GB300_PROFILE = SubstrateProfile(
    profile_id="NODE_OMEGA_GB300_FRONTIER",
    node_name="PQMS Sovereign Node Omega (GB300 Tier)",
    host_board_firmware="NVIDIA GB300 Grace Blackwell Superchip Node",
    cpu_topology="NVIDIA Grace ARM64 Neoverse V2 (72 Cores)",
    cpu_affinity_guard="NUMA-Pinned Sovereign Gate Cores 0-63",
    thermal_airflow_envelope="Direct Liquid-Cooled Datacenter Envelope",
    gpu_accelerator="NVIDIA Blackwell Ultra B300 (288 GB HBM3e)",
    vram_physical_mb=294912.0,
    vram_hard_ceiling_mb=278528.0,
    slot1_llm_budget_mb=235520.0,
    slot2_cuda_gstar_budget_mb=26624.0,
    slot3_host_reserve_mb=16384.0,
    default_llm_id="VMAX_EXTERNAL_FRONTIER_LLM",
    falcon_gate_backend="VERILATOR_SIL_OR_SG13G2_SPI_BRIDGE_ABI_IDENTICAL",
)

NODE_MIDDLEWARE_PROFILE = SubstrateProfile(
    profile_id="NODE_MIDDLEWARE_ANTIG_SWARM",
    node_name="PQMS Production Middleware Node (5x AntiG Mesh)",
    host_board_firmware="Enterprise Middleware Host",
    cpu_topology="Multi-Core x86_64 / ARM64 Service Host",
    cpu_affinity_guard="Deterministic Worker Pool",
    thermal_airflow_envelope="Continuous 24/7 Service Envelope",
    gpu_accelerator="Pluggable Local or VMAX_LLM_URL Endpoint",
    vram_physical_mb=16384.0,
    vram_hard_ceiling_mb=14900.0,
    slot1_llm_budget_mb=9200.0,
    slot2_cuda_gstar_budget_mb=3800.0,
    slot3_host_reserve_mb=1900.0,
    default_llm_id="VMAX_MIDDLEWARE_ENDPOINT",
    falcon_gate_backend="VERILATOR_SIL_QFN64_12TILE_1SPINE_100MHZ",
)


def resolve_active_substrate_profile() -> SubstrateProfile:
    """Resolve active substrate profile from environment (`NODE_ALPHA` default vs `GB300`)."""
    tier = os.environ.get("VMAX_SUBSTRATE_PROFILE", "").strip().upper()
    if tier == "NODE_OMEGA_GB300_FRONTIER":
        return NODE_OMEGA_GB300_PROFILE
    if tier == "NODE_MIDDLEWARE_ANTIG_SWARM":
        return NODE_MIDDLEWARE_PROFILE
    return NODE_ALPHA_4060TI_PROFILE


def workspace_repos_root() -> Path:
    """Return local multi-repository root directory on V-MAX-12 Node Alpha."""
    return Path("/home/nathalia/vmax_workspace/repos")


def node_v2_state_dir() -> Path:
    """Return persistent ext4 state directory for Node Alpha V2 runtime artifacts."""
    path = Path("/home/nathalia/vmax_workspace/synth_state/node_alpha_v2")
    path.mkdir(parents=True, exist_ok=True)
    return path


def constitution_manifest() -> Dict[str, str]:
    """Return immutable cryptographic constitution hashes shared by all PQMS nodes."""
    return {
        "protocol_id": PCP_V2_PROTOCOL_ID,
        "falcon_v702_class1_sha256": FALCON_V702_CLASS1_SHA256,
        "worm_v3_paper_sha256": WORM_V3_PAPER_SHA256,
        "substrate_spec_sha256": SUBSTRATE_SPEC_SHA256,
        "little_vector_seal": CANONICAL_LITTLE_VECTOR_SEAL,
    }


def bridge_credit_tachometer() -> Dict[str, object]:
    """Return empirical AI-credit consumption reference recorded for Multi-Gemini Bridge planning."""
    return {
        "reference_bundle_credits": 5000,
        "reference_bundle_eur": 54.99,
        "eur_cents_per_credit": 1.10,
        "worm_v3_full_release_measured_credits": 1907,
        "worm_v3_scope": "Lean4 + 4xSBY + Verilator-SIL + SG13G2-GLS + AuditFix + 5-Repo Release",
        "available_credits_at_v2_kickoff": 6982,
    }
