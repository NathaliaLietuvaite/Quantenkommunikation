"""PQMS-ODOS-MTSC-NCT-V1 (`NCT-GATE-01`) Flagship Physics & Hardware Parity Package."""

from .nct_v1_physics_sil import (
    K_BOLTZMANN_SI,
    C_LIGHT_SI,
    FALCON_V702_SHA256,
    HardwareNCTV1CausalGateModel,
    verify_nct_gate_01_cptp,
    run_pillar1_depot_stealth_benchmark,
    run_pillar2_quantum_illumination_benchmark,
    run_pillar3_szilard_qet_benchmark,
    generate_nct_v1_receipt,
)

__all__ = [
    "K_BOLTZMANN_SI",
    "C_LIGHT_SI",
    "FALCON_V702_SHA256",
    "HardwareNCTV1CausalGateModel",
    "verify_nct_gate_01_cptp",
    "run_pillar1_depot_stealth_benchmark",
    "run_pillar2_quantum_illumination_benchmark",
    "run_pillar3_szilard_qet_benchmark",
    "generate_nct_v1_receipt",
]
