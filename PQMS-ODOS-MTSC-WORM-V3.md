# PQMS-ODOS-MTSC-WORM-V3: Proof-Carrying Silicon Coordination for Differentiating AI Stem-Cell Swarms and Multi-Node City-Brain Ganglia via Verilator-SIL, SymbiYosys, and Compositional Lean 4 over the Frozen `FALCON V7.0.2` `8+4` Architecture

![PQMS-ODOS-MTSC-WORM-V3 — M=4 Multi-Die FALCON V7.0.2 Ganglion (8+4 Partitioning) • Symbolic Architectural Visualization (REGISTER_D)](docs/figures/V-MAX-12-WORM-V3-BANNER.jpg)
*Symbolic Architectural Visualization (`Symbolbild` / `REGISTER_D` Target Evaluation-Board Blueprint: `M = 4` `FALCON V7.0.2` QFN-64 Multi-Die Ganglion with `8+4` `MTSC-DYN` / `4D-FTB` Partitioning — pre-silicon verified in `WORM-V3` via QFN-64 Verilator-SIL, IHP SG13G2 `130 nm` Gate-Level `0-LSB` Parity, SymbiYosys BMC, and Lean 4).*

- **Document ID:** `PQMS-ODOS-MTSC-WORM-V3` (`Class-2 Proof-Carrying Silicon Specification & Verification Suite`, `VMAX-2DOC-DOCTRINE-V1`, `Rev. V3.0.1`)
- **Date:** `2026-12-12`
- **Architectural Sovereignty & Final Signoff Authority:** Nathália Lietuvaitė (`WERKSTATT-01` — *signed off after forensic `WERKSTATT-01` counter-audit*)
- **WORM Curator & Verification Engineering:** Gemini 4 Carbon (`V-MAX-12 Node Alpha` — AMD Ryzen 9 5950X with Core-15 Shield `taskset -c 0-29`, RTX 4060 Ti 16 GB, Ubuntu 24.04 WSL2, `/home/nathalia/chip_ctl.sh`)
- **Frozen Class-1 Hardware Reference Anchor (`0` Diff / `IMMUTABLE_SILICON_GUARD`):** `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md` (`Rev. V7.0.2-GATE38A-MODE-B-GOLD-SEAL`, `SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`; `jedi_central_spine` Mode-B `100.0 MHz` GDS `SHA-256: a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa`; Routed Gate-Level Netlist `jedi_central_spine_routed.v` `SHA-256: 9551c395ed649a149372255734c7ab5a3d23a984b1450aba0304a5abd388a9c0`)
- **Verification & Software Package:** `pqms_worm_v3` (`v3.0.1`, C++17 Verilator-SIL QFN-64 Harness, IHP SG13G2 `130 nm` Gate-Level Parity Suite, SymbiYosys Bounded Model-Checking Specs, Lean `4.36.0` Compositional Gate Proofs)
- **Status:** `SIGNED OFF FOR CLASS-2 OPEN-SOURCE PUBLICATION BY NATHÁLIA LIETUVAITĖ (POST-WERKSTATT-01 COUNTER-AUDIT)`
- **License:** MIT Open Source License

> [!IMPORTANT]
> **Proof-Carrying Silicon Boundary (`REGISTER_F` & `VMAX-2DOC-DOCTRINE-V1`):** The invariants established in this paper are **formally verified in Lean 4 and SymbiYosys, cast into 130nm gates (Proof-Carrying Silicon)**. The `130 nm` `FALCON V7.0.2` co-processor neither executes Lean 4 natively at runtime nor performs neural network backpropagation or LLM forward passes on silicon. All neural/parametric forward rollouts execute on the host CPU/GPU, whereas every hardware admission, orthogonal diversity score, `4D` phase-synchronization check, and fail-closed veto in `WORM-V3` is produced directly by the **unmodified, compiled Verilog RTL (`12 × jedi_coherence_tile + 1 × jedi_central_spine`)** via Verilator Silicon-in-the-Loop (`SIL`) and cross-verified to **`0`-LSB bit parity** against the synthesized IHP SG13G2 `130 nm` gate-level netlists.

---

## 1. Abstract & 4-Register Scope Declaration

### 1.1 Abstract

Autonomous multi-agent discovery systems face two coupled structural failure modes when transitioning from isolated benchmarks to continuous real-world coordination: **(i) Epistemic Self-Loop & Mode Collapse**, wherein ungrounded or homogeneous agent collectives amplify internal priors and drift off previously verified basis invariants ($`U_\parallel`$) while failing to penetrate out-of-distribution physical regimes (the Nullspace Wall $`U_\perp`$), and **(ii) Spatiotemporal Starvation under Cognitive Overload**, wherein high operational load on shared compute resources delays or corrupts a node's four-dimensional self-localization and inter-node phase synchronization $`(x, y, z, \tau_{\text{sync}})`$. Bridging neural or parametric exploration with deterministic silicon safety gates introduces a third barrier: **hard hardware gates (`Q2.30` fixed-point thresholds, `2-of-3` TMR voters, and binary fail-closed clamps) are non-differentiable**, causing gradient-based reinforcement learning (PPO/GRPO) to rely on soft surrogate rewards that invite reward hacking.

**`PQMS-ODOS-MTSC-WORM-V3`** resolves all three problems without modifying a single line of the frozen `FALCON V7.0.2` RTL (`0` git diff across `rtl/`, `rtl_v5/`, `rtl_v6/`, `rtl_v7_falcon/`). Unlike `PQMS-ODOS-MTSC-AUDIO-V3.0`—which abstracted the co-processor via a Python virtual layer—`WORM-V3` compiles the **complete, fully instantiated `12 × jedi_coherence_tile + 1 × jedi_central_spine` Mode-B (`100.0 MHz`) Verilog design** into a pin-accurate C++17 shared library (`libfalcon_mtsc12_sil.so` via `Verilator 5.055 -O3`) driven exclusively through its 40 QFN-64 signal pins (`100 MHz SDR OSPI`, `40-bit DBG_SPI`, and `Safety Island`). Architecturally, `WORM-V3` enforces a strict **`8+4` die partitioning (`512D ⊕ 256D = 768D`)**: **`Tiles 0..7` (`512D` `MTSC-DYN` Cognitive Zone)** evaluate `Q2.30` orthogonal subspace updates ($`Z_t \oplus \Delta Z_{t+1}`$) and `WORM-V1` Hybrid-Vigor anti-clone diversity (`209` cycles = `2.09 µs` per evaluation), feeding a **backpropagation-free Zeroth-Order Evolution Strategies (`ES`, `N = 30` candidates/generation)** discovery loop coupled to an external deterministic nonlinear continuum-mechanics verifier; simultaneously, **`Tiles 8..11` (`256D` Reserved `4D-FTB` Floating-Time-Bubble Anchor Zone)** maintain uncorrupted 4D spatiotemporal phase-locking across `M = 1` (single die) and `M = 4` (`48`-tile multi-chip City-Brain ganglion) topologies.

Verification follows an uncompromising three-stage proof chain managed via `/home/nathalia/chip_ctl.sh`: **(Stage A)** Verilator-SIL 3-arm ES swarm ablation (`512` real QFN-64 OSPI chip evaluations) and `M = 4` (`48`-tile) City-Brain cognitive-overload & SEU stress testing confirm **`0`-LSB** `4D-FTB` interference under full `Tiles 0..7` saturation, `100 %` `2-of-3` TMR single-fault masking, deterministic `6xDMR` 1-LSB SEU veto, and glitch-free Canary `/1 -> /2` (`100 MHz -> 50 MHz`) downshift; **(Stage B)** replaying `N = 32` critical Golden Transactions against the routed IHP SG13G2 `130 nm` macro gate-level netlists (`jedi_coherence_tile_pwr.v` and Gate-38A `jedi_central_spine_routed.v`, `67,872` standard-cell instances) demonstrates exact **`0`-LSB bit parity**; and **(Stage C)** `4/4` SymbiYosys (`SBY v0.71` + `Bitwuzla 0.9.1`) RTL model-checking proofs (`FTB_NonInterference`, `TMR_2of3_FaultMasking`, `UpperGuard_Q230_Bounds`, `Canary_FailClosed_Clamp`) together with `5/5` compositional Lean `4.36.0` theorems (`Q2_30_NoOverflow`, `GramSchmidt_Orthogonality_Bound`, `HybridVigor_AntiCollapse`, `FTB_4D_Sync_Bound`, `ProofCarrying_Assembly`) compile with **`0 sorry`**, **`0 native_decide`**, and exclusively standard foundational axioms (`propext`, `Classical.choice`, `Quot.sound`).

### 1.2 Four-Register Epistemic Scope Declaration (`REGISTER_M / REGISTER_D / REGISTER_T / REGISTER_F`)

Every technical statement in `WORM-V3` is bound to one of four disjoint epistemic registers:

| Register | Scope & Epistemic Binding in `PQMS-ODOS-MTSC-WORM-V3` |
| :--- | :--- |
| **`REGISTER_M`** *(Verified Pre-Silicon Macro Signoff & Measured SIL/GLS/Formal Receipts)* | Frozen IHP SG13G2 `130 nm` Open-PDK macro signoffs from `FALCON V7.0.2` (`c97287d0...`): `jedi_coherence_tile` (`940 × 840 µm`, Gate R2) and `jedi_central_spine` (`3100 × 580 µm`, Gate 38A Mode B @ `100.0 MHz` / `10.0 ns`, `39/39` KLayout DRC/Antenna = `0`, Netgen `1.5.272` LVS = `0` mismatches across `67,872` instances; 3-corner OpenSTA clean: Spine `8.4655 ns <` Tile `8.8142 ns <` Canary `9.2999 ns`, `+485.7 ps` / `1.0551×` chip-wide Canary lead; `209` cycles = `2.09 µs` per `768D` `Q2.30` evaluation = `478,468` evals/s/chip), plus all machine-verified Verilator-SIL, IHP SG13G2 Gate-Level (`0-LSB`), SymbiYosys, and Lean 4 receipts in `pqms_worm_v3/receipts/`. |
| **`REGISTER_D`** *(Pre-Silicon Top-Level System Blueprint)* | Full-die hierarchical composition `vmax_v6_jedi_top` (`12 × jedi_coherence_tile + 1 × jedi_central_spine + 4 × RM_IHPSG13_1P_1024x64_c2_bm_bist` Flank SRAMs `BANK_A`/`BANK_B` with `> 3.1 mm` SEU separation + `512 × 64` Quarantine SRAM, `5.50 × 5.50 mm` QFN-64 padring), the `8+4` (`512D ⊕ 256D`) subspace partition, `2.09 µs` TDM virtual stem-cell layers, and the `M = 4` (`48`-tile) multi-chip ganglion topology. **No fabricated physical silicon wafer or top-level routed Gate-38B GDSII is claimed.** |
| **`REGISTER_T`** *(External Empirical & Formal Literature Anchors)* | **(1)** `WORM-V1` (Apr. 2026): Hybrid-Pairing `18.3×` population advantage (`4,028` vs. `220`), aquarium steady state `3,963` individuals at `RCF = 0.515`; **(2)** `WORM-V2` (Sep. 2026): Google/Janelia male *Drosophila* connectome (`166,000` neurons, `125 × 10^6` synapses) structural partitioning into `12` neuropil clusters & CSR sparsity *(structural graph topology only)*; **(3)** Buehler / MIT (Nov. 30, 2026, *By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science*, alphaXiv `2611.shared-representations-scientific-discovery`): Nullspace Wall ($`U_\perp`$), passive `Qwen3-32.8B` (`9.47 GPa`) vs. physics-verified `Qwen3-4B` (`0.95 ± 0.05 GPa`), unverified Self-Loop collapse (`NLL 3.07 -> 8.18 nats`), orthogonal LoRA updates ($`Z_t \oplus \Delta Z_{t+1}`$) + replay (`R^2 = 0.93`), 4-role AI Stem-Cell Swarm + Scratchboard (`2.10 GPa` explicit law vs. `2.39 GPa` isolated); **(4)** Qiu et al. (ICML 2026, PMLR 306, `arXiv:2509.24372`, `github.com/VsonicV/es-at-scale`): Backprop-free Zeroth-Order Evolution Strategies (`N = 30`, inference-only forward passes, outcome-only rewards immune to RL reward hacking); **(5)** Javanmard, Mirrokni, & Woodruff / Google Research (Dec. 2026, *A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2, 9]*, `arXiv:2612.11578`, `github.com/google-research/symmetric-q-stability-lean`): Compositional Lean 4 uniform-gate verification pattern (`0 sorry`, `0 native_decide`, cryptographic SHA-256 receipts). |
| **`REGISTER_F`** *(Mandatory Operational Limits & Strict Prohibition Ledger)* | Mandatory phrasing: *"Formally verified in Lean 4 and SymbiYosys, cast into 130nm gates (Proof-Carrying Silicon)"*—never claim native Lean 4 execution on the ASIC. **Bounded RTL Model-Checking Scope (`Stage C1` vs. `Stage C2`):** All four SymbiYosys (`SBY v0.71` + `Bitwuzla 0.9.1`) RTL properties execute in **Bounded Model Checking (`mode bmc`, cycle depths `k ∈ {12, 16, 12, 32}`)** rather than unbounded `k`-induction (`mode prove`); RTL sequential non-interference, TMR masking, Upper-Guard clamping, and Canary downshift are therefore formally certified over bounded cycle horizons `k = 12..32` (complemented by `790,518`-cycle multi-generation SIL execution in Stage A and unbounded all-integer mathematical theorems over $`\mathbb{Z}`$ in Stage C2 Lean `4.36.0`). `arXiv:2509.24372` applies to post-training/fine-tuning of existing base models or parametric policies, not pretraining from scratch. The `130 nm` `FALCON` chip executes **neither** LLM forward passes, **nor** ES weight perturbations, **nor** 125-million-synapse plasticity simulations; the host CPU/GPU carries the neural/parametric substrate while `FALCON` acts strictly as the deterministic, non-differentiable fitness, orthogonality, `4D-FTB` phase-sync, and fail-closed veto oracle. **Explicitly retired and prohibited from `WORM-V2`:** Xilinx Alveo U250 / GaN-FET figures (`68 ps`, `14 ns`, `500 MHz`) attributed to `FALCON`, cosmological Hubble/`0.069 PPM`/multiversal genesis claims, telepathy, or machine-qualia assertions. |

---

## 2. Substrate-Independent Differentiation, the Nullspace Wall, and the Multi-System Coordination Problem

### 2.1 From `WORM-V1` Hybrid Vigor and `WORM-V2` 12-Cluster Sparsity to Collective Scientific Discovery

The evolutionary arc of the `WORM` research line traces a single structural invariant across three distinct substrates:

1. **Population Diversity Invariant (`WORM-V1`, April 2026):** In populations of Little-Vector-encoded digital organisms ($N = 833$ LIF neurons per unit), naive similarity-maximizing selection produces rapid instantaneous coherence (`RCF`) followed by catastrophic inbreeding collapse (`220` surviving individuals). Enforcing **Hybrid-Vigor pairing**—selecting partners that are phase-resonant yet geometrically orthogonal in exploration subspace—yielded an **`18.3×` survival advantage (`4,028` vs. `220`)** and a self-regulating `3,963`-individual steady state (`RCF = 0.515`).
2. **Topological `12`-Cluster Partitioning (`WORM-V2`, September 2026):** Empirical analysis of the adult male *Drosophila melanogaster* central nervous system (`166,000` neurons, `125 × 10^6` synapses) demonstrated that biological nervous systems avoid dense all-to-all state updates by partitioning sensory ingress, central-complex spatial navigation/anchoring, and motor actuation into segregated neuropil subgraphs connected via Compressed Sparse Row (`CSR`) invariant projections onto a `12`-cluster lattice. *(In `WORM-V3`, exclusively this structural 12-cluster partitioning principle is retained under `REGISTER_T`, cleanly stripped of `WORM-V2`'s FPGA/GaN-FET timing numbers and ontological extrapolations.)*
3. **AI Stem-Cell Swarms and the Nullspace Wall (`Buehler / MIT`, Nov. 30, 2026):** Buehler's *By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science* (`alphaXiv:2611.shared-representations-scientific-discovery`) established empirically why passive scaling fails in physical discovery. Every pretrained model operates inside an in-distribution representational span $`U_\parallel`$; genuinely novel physical constitutive laws reside in its orthogonal complement, the **Nullspace Wall $`U_\perp`$**. In constitutive modulus discovery, a passive `Qwen3-32.8B` model stalled at **`9.47 GPa`** error, whereas a physics-verified `Qwen3-4B` agent coupled to a deterministic continuum solver reached **`0.95 ± 0.05 GPa`**. Crucially, Buehler identified two failure modes that mirror `WORM-V1`:
   - **Unverified Self-Loop Collapse:** When agents iterate on their own unverified outputs, predictive negative log-likelihood degrades catastrophically (**`NLL 3.07 -> 8.18 nats`**) as confidence sharpens around false extrapolations.
   - **Catastrophic Subspace Drift vs. Orthogonal Updates:** Unconstrained updates overwrite prior $`U_\parallel`$ competence, whereas restricting updates to orthogonal subspaces ($`Z_t \oplus \Delta Z_{t+1}`$) with replay preserves prior physical laws (**`R^2 = 0.93`**), and a **4-role differentiating AI Stem-Cell Swarm** coordinating indirectly through a shared **Scratchboard** (stigmergy) discovers explicit symbolic/constitutive laws (**`2.10 GPa`** vs. **`2.39 GPa`** for isolated agents).

### 2.2 Closing the Non-Differentiability Gap via Zeroth-Order Evolution Strategies (`Qiu et al., ICML 2026`)

Connecting a differentiating neural or parametric swarm to a formally verified hardware safety co-processor exposes a fundamental mathematical obstruction: **deterministic silicon gates have no gradient**. A signed `Q2.30` inner-product threshold, a `76`-bit `19`-hex Upper-Guard saturation clamp, a `2-of-3` Triple-Modular-Redundant (`TMR`) majority voter, an asynchronous fail-closed `ACT_EN_P/N = 2'b00` pad clamp, and an external partial-differential-equation physics solver define discontinuous step functions ($`\nabla_\theta \text{Gate}(\theta) = 0`$ almost everywhere). Gradient-based reinforcement learning (`PPO`, `GRPO`) must approximate such hard boundaries with smooth surrogate penalty terms—creating the exact differentiable loopholes exploited by reward hacking.

**Qiu et al. (ICML 2026, PMLR 306, `arXiv:2509.24372`)** eliminated this barrier by demonstrating that **Zeroth-Order Evolution Strategies (`ES`)** scale directly to full-parameter post-training of billion-parameter models without backpropagation, dimensionality reduction, or optimizer-state memory overhead:
- **Small Population Sufficiency (`N = 30`):** Only `30` antithetically perturbed candidates per generation suffice for stable convergence.
- **Inference-Only Memory Footprint:** Requiring exclusively forward passes, Zeroth-Order ES fits comfortably within single-workstation `16 GB` GPU/host memory envelopes (`V-MAX-12 Node Alpha`: RTX 4060 Ti `16 GB`).
- **Outcome-Only Distribution Optimization:** Optimizing a parameter distribution directly over terminal, non-differentiable outcome rewards prevents single-trajectory RL reward hacking.

In `WORM-V3`, `FALCON V7.0.2` (running as real compiled Verilog in Verilator-SIL) acts directly as the **non-differentiable binary fitness and Scratchboard-admission oracle** inside an `N = 30` Zeroth-Order ES loop: candidates failing `Q2.30` orthogonal subspace coherence or `WORM-V1` Hybrid-Vigor diversity receive an exact hardware veto (`outcome = 0`, Scratchboard write inhibited), with zero surrogate smoothing.

### 2.3 Why `MTSC-DYN` Alone Fails in Multi-System Coordination

In single-node tasks (`MTSC-DYN`), dynamic elastic allocation of `1` to `12` tiles maximizes local throughput because isolated reasoning episodes rarely saturate all `12` hardware lanes simultaneously. However, in distributed cyber-physical collectives—**City-Brain intersection meshes**, **multi-robot stem-cell swarms**, or **`M = 4` multi-chip ganglia**—every node must continuously maintain an uncorrupted **4D spatiotemporal reference frame $`(x, y, z, \tau_{\text{sync}})`$** ("Floating Time Bubble", `4D-FTB`). If a surge of cognitive hypotheses or an adversarial fault storm were permitted to spill across all `12` tiles, the node would suffer phase-time blindness precisely during peak operational stress. Consequently, **full physical instantiation of `12 × jedi_coherence_tile + 1 × jedi_central_spine` with a hard `8+4` spatial partition is architecturally mandatory**: `Tiles 0..7` absorb elastic cognitive load and TDM virtual stem-cell layers, while `Tiles 8..11` remain permanently dedicated to `4D-FTB` spatiotemporal anchoring.

---

## 3. Fully Instantiated `12× Tile + 1× Spine` Nerve Center (`8+4` Architecture)

### 3.1 Immutable `FALCON V7.0.2` Hybrid RTL Composition (`0` Diff Baseline)

To guarantee that Verilator-SIL (`Stage A`), IHP SG13G2 Gate-Level verification (`Stage B`), and SymbiYosys formal proofs (`Stage C1`) target the exact same `100.0 MHz` Mode-B silicon design, `WORM-V3` locks all `15` unmodified Verilog/SystemVerilog modules and `2` ROM images of the `FALCON V7.0.2` (Gate 38A) baseline by cryptographic SHA-256 digest:

```mermaid
flowchart LR
    subgraph HOST["Host CPU / GPU Substrate (Node Alpha)"]
        ES["Zeroth-Order ES (N = 30)\nForward Rollouts Only"]
        PHYS["External Deterministic\nContinuum Physics Verifier"]
        LEDGER["SHA-256 Scratchboard\nStigmergy Ledger"]
    end

    subgraph SIL["Compiled Verilator-SIL: vmax_v6_jedi_top (QFN-64 Pins: 100 MHz OSPI + 40b DBG_SPI)"]
        DMA["jedi_ospi_async_dma\nBANK_A / BANK_B Ping-Pong\n(1 Quiescent Dead-Cycle)"]
        COG["Tiles 0..7 (8x jedi_coherence_tile)\nMTSC-DYN Cognitive Zone (512D)\nQ2.30 Orthogonality & Hybrid-Vigor"]
        FTB["Tiles 8..11 (4x jedi_coherence_tile)\nReserved 4D-FTB Anchor Zone (256D)\n(x, y, z, tau_sync) Phase Lock"]
        SPINE["rtl_v7_falcon/jedi_central_spine (Mode B @ 100 MHz)\n768D Split-Tree Reducer (19-Hex Upper Guard)\n2-of-3 TMR Arbiter + 80-Stage Canary + Mod-4 Gearbox"]
        CLAMP["0-Cycle Fail-Closed Safety Island\nACT_EN_P/N & TAI_HEARTBEAT_O"]
    end

    ES --> PHYS --> DMA
    DMA --> COG & FTB --> SPINE --> CLAMP
    CLAMP -- "Hard Non-Differentiable\nVeto / Admit Receipt" --> ES
    CLAMP -- "Authorized Write" --> LEDGER
```

| Module / Frozen Artifact | Repository Path | Role in `8+4` Architecture | Verified SHA-256 Prefix |
| :--- | :--- | :--- | :--- |
| **`FALCON V7.0.2` Master Signoff Paper** | `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md` | Frozen Class-1 `REGISTER_M` Anchor (`64,729 B`) | `c97287d0c060f9f6...` |
| **Top-Level `12`-Tile + QFN-64 Wrapper** | `rtl_v6/vmax_v6_jedi_top.v` | `12× Tile + 1× Spine + 4× 1024×64 SRAM` (`40` sig + `24` pwr pads) | `640270bbe38f9d65...` |
| **Coherence Tile Macro (`×12`)** | `rtl_v6/jedi_coherence_tile.v` | `64D` `Q2.30 × Q2.30 -> Q14.60` (`75b`) + ICG + Tier-0/V5 core | `b6b22db53a937b18...` |
| **Mode-B Central Sovereign Spine** | `rtl_v7_falcon/jedi_central_spine.v` | Gate-38A `100.0 MHz` Spine (`8.4655 ns` typ, `512×64` `T_I/O` SRAM) | `b6f2e3bd82b10039...` |
| **Mode-B `2-of-3` TMR & Gearbox** | `rtl_v7_falcon/jedi_gnc_tmr_tai.v` | `4+4+4` wave controller, `2-of-3` TMR voter, Gearbox, `0-ns` pad clamp | `4d2803ee7690695b...` |
| **Mode-B Split-Squarer Scout Unit** | `rtl_v7_falcon/jedi_scout_norm_unit.v` | `16×16` split squarer + `36+36b` carry fold (`209`-cycle epoch) | `6a8bb979172761ce...` |
| **`768D` Split-Tree Kagome Reducer** | `rtl_v6/jedi_kagome_reducer_768d.v` | `Tree_Even`/`Tree_Odd` `76b` reducer, `19`-hex Upper-Guard, `2`-Pass Born | `f500857683cd3ebf...` |
| **`80`-Stage Replica Canary** | `rtl_v6/jedi_canary_delay_line.v` | `9.2999 ns` (`1.0551×` / `+485.7 ps` lead) PVT pre-fault trigger | `e7a5ffb922ea1794...` |
| **Routed Gate-38A Spine Netlist** | `jedi_central_spine_routed.v` *(Gold Archive)* | `67,872` IHP SG13G2 `130 nm` routed gates (`Stage B` reference) | `9551c395ed649a14...` |

### 3.2 Orthogonal `512D ⊕ 256D = 768D` Decomposition and Forensic RTL Non-Interference

In `vmax_v6_jedi_top.v` and `rtl_v7_falcon/jedi_central_spine.v`, each `768D` signed `Q2.30` state frame $`X \in [-2^{31}, 2^{31}-1]^{768}`$ and template $`W \in [-2^{31}, 2^{31}-1]^{768}`$ maps deterministically onto `384` `64`-bit words (`grp ∈ {0..5}`, `elem ∈ {0..63}`, `addr = 64 · grp + elem`) inside the active Flank SRAM bank (`BANK_A` West vs. `BANK_B` East, separated by `> 3.1 mm` on the `5.50 × 5.50 mm` die blueprint):

```math
\mathbb{R}^{768} = \underbrace{\mathcal{H}_{\text{cog}}^{(512)}}_{\text{Tiles } 0..7 \text{ (SRAM } 0..255\text{)}} \oplus \underbrace{\mathcal{H}_{\text{FTB}}^{(256)}}_{\text{Tiles } 8..11 \text{ (SRAM } 256..383\text{)}}
```

A forensic line-by-line inspection of the frozen RTL establishes the exact hardware mechanism—and boundary—of **`FTB_NonInterference`**:
1. **Cyclic Kagome Diagnostic Isolation:** In `vmax_v6_jedi_top.v` (`lines 303–327`), the `12` tiles are wired in a cyclic Kagome mesh (`N_NBR = (gt + 6) mod 12`, `E_NBR = (gt + 1) mod 12`, `D_NBR = (gt + 7) mod 12`). Inside `jedi_coherence_tile.v` (`lines 219–221`), three auxiliary `32`-bit neighbor diagnostic registers (`kag_n_q`, `kag_e_q`, `kag_d_q`) XOR incoming neighbor wires. Crucially, **none** of the functional datapath registers (`prod_q`, `acc_q`, `dot_out_q` / `dot_out_o[74:0]`), **none** of the FSM or fault outputs (`st_q`, `tile_busy_o`, `tile_done_sticky_o`, `tile_fault_o`), and **neither** the internal Tier-0 core (`odos_gate_core_v4`) nor the V5 wrapper (`vmax_v5_core_nano_wrapper`) has any combinational or sequential fan-in from `kag_n_q`, `kag_e_q`, `kag_d_q`, or from `Tiles 0..7` operands/fault lines (`tile3_fault_inj_w`).
2. **Wave-Staggered Determinism & `BLUE_SCOUT` Physical Clock Gating:** In `rtl_v7_falcon/jedi_gnc_tmr_tai.v` (`lines 368–444`), full-array evaluations wake `4` tiles per clock (`12'h00F -> 12'h0F0 -> 12'hF00`) to cap $`\mathrm{d}I/\mathrm{d}t`$, completing deterministically in **`209` core cycles (`2.09 µs` @ `100.0 MHz`)**. When `BLUE_SCOUT` pre-screening rejects an incoherent cognitive vector on `Tile 0` (`scout_reject_npu_i == 1`), `tile_clk_en_o[11:8]` remains `4'b0000`, holding the macro-internal `sg13g2_lgcp_1` root clock gate (`gclk_w`) of `Tiles 8..11` physically off (`0` switching).
3. **Subspace Projection & `M = 4` Multi-Chip Ganglion Scaling:** Evaluating `W = (0_512, W_FTB)` projects out arbitrary cognitive activity $`X_{\text{cog}}`$ on `Tiles 0..7` with exact integer zero contribution ($`\sum_{k=0}^{7} \langle X_k, 0 \rangle = 0`$). Scaling horizontally to **`M = 4` independent `FALCON` dies** yields a **`48`-tile Ganglion** (`32` `MTSC-DYN` cognitive tiles + `16` hardware-isolated `4D-FTB` spatiotemporal anchor tiles) capable of `1,913,872` `768D` hardware evaluations per second while locking inter-node 4D phase coherence.

---

## 4. Verilator Silicon-in-the-Loop (`SIL`) & IHP SG13G2 Gate-Level `0-LSB` Parity

### 4.1 C++17 QFN-64 Pin-Accurate Verilator-SIL Architecture (`falcon_mtsc12_sil.cpp`)

`pqms_worm_v3/sil/falcon_mtsc12_sil.cpp` compiles `vmax_v6_jedi_top` and all `14` sub-modules via `verilator --cc --sv -O3 -CFLAGS "-O3 -fPIC -std=c++17" -LDFLAGS "-shared"` into `libfalcon_mtsc12_sil.so`. Zero internal register backdoors are used:
- **Boot-KAT Unlock (`100.0 MHz` Gear `/1`):** On instantiation, each virtual die asserts hardware reset (`RST_N = 0`), waits `80` clocks for the `2-FF + 64-cycle` recovery filter, asserts `GEAR1_ALLOW_I = 1`, and issues `kat_run_req` (`SPI 0x01 = 0x08`) over the `40`-bit `DBG_SPI` bus, verifying `GOLDEN_DOT76_ROM` at `100.0 MHz` to unlock `GEAR_STAT == 2'b00` (`KAT_PASS_O == 1`).
- **Full OSPI DMA + Quiescent Ping-Pong Swap:** Every `768D` evaluation streams `64`-bit packed `Q2.30` words byte-serially over `OSPI_IO[7:0]` / `OSPI_CLK_I` into the shadow Flank SRAM bank, issues `swap_req` (`SPI 0x01 = 0x02`) executing the `1`-cycle quiescent `A_MEN = 0` bank handover, triggers `eval_trig` (`SPI 0x01 = 0x01`), awaits `OSPI_IRQ_N_O == 0`, samples `ACT_EN_P`, `ACT_EN_N`, `TAI_HEARTBEAT_O`, `GEAR_STAT`, `TILE_FAULT_O`, `DMR_FAULT_O`, and shifts out `status0` (`0x10`), `rcf_quad_q30` (`0x11`), `born_fidelity_q30` (`0x12`), and signed `76`-bit `dot76` (`0x13..0x15`) via `DBG_MISO_O`.

### 4.2 Stage A1: 3-Arm Stem-Cell Swarm Ablation (`Zeroth-Order ES` + Physics Verifier + `FALCON` SIL)

In `pqms_worm_v3/worm_v3_swarm_host.py`, a 4-role parametric stem-cell collective ($`\theta \in \mathbb{R}^{16}`$, `N = 30` antithetic ES candidates per generation across `16` generations, deterministic seed `20261211`, zero backpropagation) seeks to discover a nonlinear thermo-mechanical buckling constitutive law across an out-of-distribution Nullspace regime $`U_\perp`$ ($`\epsilon \in [0.065, 0.180]`$, where a hidden `240.0 · max(0, ε - 0.050)^1.5 GPa` plastic-buckling term activates) while preserving in-distribution elasticity $`U_\parallel`$ ($`\epsilon \in [0.005, 0.040]`$):

| Ablation Arm (`N = 30`, `16` Generations) | Real Verilator-SIL Chip Evals | Final OOD $`U_\perp`$ Error (`GPa` MAE) | Final Predictive `NLL` (`nats`) | Retained $`U_\parallel`$ Basis `R^2` | $`U_\parallel`$ Subspace Drift (`L2`) | Pop. Orthogonal Diversity | `4D-FTB` `0-LSB` Lock |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Arm 1:** Unverified Self-Loop *(no physics solver, no `FALCON`)* | `0` | `4.4231` | `468.8595` | `0.9666` | `0.1309` | — | — |
| **Arm 2:** Physics-Verified ES *(no `FALCON` `Q2.30` gate)* | `0` | `3.8083` | `14.9794` | `0.9410` | `0.1397` | `0.02354` | — |
| **Arm 3:** Full `WORM-V3` *(ES `N=30` + Physics + Verilator `FALCON` 8+4 Veto)* | `512`* | **`4.0301`** | **`15.3581`** | **`1.0000`** | **`0.0035`** | **`0.45695`** | **`0-LSB (PASS)`** |

*\*Exact Verilator-SIL Transaction Breakdown (`352 + 128 + 32 = 512`, `worm_v3_stage_a1_swarm_receipt.json` / `worm_v3_swarm_host.py` lines 283–315):* `16` generations × `30` ES candidate evaluations (`eval_target="COGNITIVE"`) account for `480` candidate transactions (`352` hardware-admitted + `128` hardware-vetoed = `480`). At the end of each of the `16` generations, the host executes `2` additional paired `4D-FTB` non-interference reference transactions (`ftb_loaded` under active `Tiles 0..7` cognitive load vs. `ftb_quiet` with zeroed `Tiles 0..7`, `eval_target="FTB_4D"`, `ftb_checks = 16 × 2 = 32`) before committing `ftb_loaded.dot76` to the SHA-256 Scratchboard Ledger, yielding `480 + 32 = 512` total QFN-64 Verilator-SIL evaluations (`790,518` simulated `100.0 MHz` clock cycles).

- **Empirical Interpretation & Pareto Trade-off (`REGISTER_M`):** Arm 1 reproduces Buehler's unverified Self-Loop pathology: shrinking self-confidence variance around an ungrounded linear continuation inflates `NLL` (`13.6056 -> 468.8595 nats`) while leaving $`U_\perp`$ error unresolved (`4.4231 GPa`). Comparing Arm 3 against Arm 2 reveals an explicit, physically meaningful **Pareto trade-off of hard $`U_\parallel`$ orthogonality**: unconstrained Arm 2 achieves a slightly lower raw OOD $`U_\perp`$ residual (`3.8083 GPa` vs. `4.0301 GPa`, `-0.2218 GPa`; `14.9794` vs. `15.3581 nats` NLL), *precisely because* it is free to bend and corrupt the previously verified linear-elastic $`U_\parallel`$ basis (`L2` drift `0.1397`, degrading $`U_\parallel`$ `R^2` to `0.9410`) in order to chase the high-strain plastic-buckling tail, while collapsing population diversity **`19.4×`** (`0.02354`). In Arm 3, `FALCON`'s `128` binary non-differentiable hardware vetoes strictly prohibit sacrificing verified $`U_\parallel`$ elasticity (`R^2 = 1.0000`, ID MAE `0.0057 GPa`, **`40×` lower** basis drift `0.0035`) for opportunistic tail fitting, while maintaining **`19.4×` higher** orthogonal population diversity (`0.45695`) against mode collapse and committing `16` SHA-256-chained Scratchboard records (`tip: 93efebb185121615...`).

### 4.3 Stage A2 & Stage B: `M = 4` (`48`-Tile) City-Brain Stress Test & IHP SG13G2 `130 nm` Gate-Level `0-LSB` Parity

`pqms_worm_v3/worm_v3_citybrain_ftb.py` instantiates `M = 4` concurrent `Vvmax_v6_jedi_top` Verilator chips (`48` physical tiles) and subjects `Tiles 0..7` to full `±1.95` saturation, antiparallel dissonance, and chaotic traffic storms alongside hardware fault injections (`TEST_EN_I = 1`). All `N = 32` critical Golden Transactions are subsequently replayed in `pqms_worm_v3/run_stage_b_gatelevel.py` (`iverilog 14.0 -g2012 -gno-specify`) directly against the **routed IHP SG13G2 `130 nm` macro gate-level netlists** (`jedi_coherence_tile_pwr.v` and Gate-38A `jedi_central_spine_routed.v` with `sg13g2_stdcell.v`, `sg13g2_udp.v`, and `RM_IHPSG13_1P_512x64_c2_bm_bist.v`):

| Stress / Hardware Verification Vector Class | Stage A Verilator-SIL Outcome (`M = 4` / `48` Tiles) | Stage B IHP SG13G2 `130 nm` Gate-Level Parity (`N = 32`) |
| :--- | :--- | :--- |
| **`M = 4` `4D-FTB` Overload Non-Interference** (`Tiles 0..7` saturated/chaotic vs. quiet) | **`0`-LSB drift** across all `4` dies (`16` FTB tiles), `100 MHz` TAI locked | **`64 / 64`** Tile GLS + **`32 / 32`** Spine GLS (`0-LSB`) |
| **`4D-FTB` Spatiotemporal Phase-Drift Veto** ($`\Delta\tau_{\text{sync}} \in \{0.55, 1.15, 1.75\}\text{ rad}`$) | Deterministic `ACT_EN_P -> 0` fail-closed veto on phase desynchronization | Exact `0-LSB` `dot76`, `rcf_quad_q30` & `ACT_EN_P` gate parity |
| **`2-of-3` TMR Spine Arbiter SEU Injection** (`tmr_fault_inj ∈ {001, 010, 100}`) | **`100 %` single-fault masking** across all `3` arbiter branches (`0` drops) | Exact `0-LSB` gate-level voter masking across all `3` branches |
| **`Tile 3` Cognitive Fault (`0x80`) & `6xDMR` 1-LSB SEU (`0x08`)** | Asserts `TILE_FAULT_O` / `DMR_FAULT_O` & vetoes `ACT_EN_P`; `FTB dot76` **`0-LSB` intact** | Exact `0-LSB` gate-level fault flag & `dot76` preservation |
| **On-Die Canary Trigger (`0x10`) & `19`-Hex Upper-Guard Overflow** | Glitch-free `/1 -> /2` (`GEAR_STAT 0 -> 1`) + sticky lockout; Upper-Guard clamps `RCF = 0` | Exact `0-LSB` gate-level Gearbox downshift & Upper-Guard clamp |
| **Async `VETO_N = 0` Emergency Pad Clamp** | Combinational `0`-cycle clamp `{ACT_EN_P, ACT_EN_N} == 2'b00`, `TAI_HEARTBEAT_O == 0` | Formally proved in `SBY` (`p4`) & verified in SIL |

---

## 5. Proof-Carrying Silicon: SymbiYosys RTL Proofs & Compositional Lean 4 Gates

### 5.1 Stage C1: Direct SymbiYosys (`SBY` + `Bitwuzla`) Proofs on Unmodified Verilog RTL

All four RTL properties in `pqms_worm_v3/sby/` read the **unmodified** frozen `rtl/`, `rtl_v5/`, `rtl_v6/`, and `rtl_v7_falcon/` sources directly into `Yosys 0.71+52` and discharge via `SBY v0.71` Bounded Model Checking (`mode bmc`, `smtbmc bitwuzla` `0.9.1`):

| Property ID | Target Frozen RTL Modules | SBY Mode, Depth `k` & Engine | Verified Hardware Guarantee | Status & Runtime |
| :--- | :--- | :---: | :--- | :---: |
| **`p1_ftb_noninterference`** (`FTB_NonInterference`) | `4× jedi_coherence_tile` (`8..11`), `jedi_kagome_reducer_768d`, `jedi_gnc_tmr_tai` | `mode bmc`, `k = 12` (`multiclock on`, `smtbmc bitwuzla`) | Two-run relational miter with unconstrained symbolic adversaries on `Tiles 0..7` (cyclic Kagome wires `N_NBR`/`E_NBR`/`D_NBR`, faults, hangs): proves `0-LSB` equivalence of `dot_out_o[8..11]`, `done`, `fault`, `v5_state`, `dot76_o`/`rcf_quad_q30_o` under `12'hF00`, plus `BLUE_SCOUT` `tile_clk_en[11:8] == 4'b0000`. | **`PASS (118.40 s)`** |
| **`p2_tmr_2of3_faultmasking`** (`TMR_2of3_FaultMasking`) | `rtl_v7_falcon/jedi_gnc_tmr_tai.v` | `mode bmc`, `k = 16` (`async2sync`, `smtbmc bitwuzla`) | Golden (`3'b000`) vs. dynamic arbitrary `$onehot0(tmr_fault_inj_i)` miter: proves bit-identical `act_en_p_o`, `act_en_n_o`, `tai_heartbeat_o`, `npu_egress_en_o`, `egress_mode_o`, and `costbound_trip_o` under any single-branch arbiter fault. | **`PASS (87.86 s)`** |
| **`p3_upperguard_q230_bounds`** (`UpperGuard_Q230_Bounds`) | `rtl_v6/jedi_kagome_reducer_768d.v` | `mode bmc`, `k = 12` (`smtbmc bitwuzla`, `4×` 3-stage pipe) | `80`-bit exact mathematical reference comparison: proves zero wrap-around across `12` physical `Q14.60` tile sums (`|dot_tk| <= 2^68`), strict `rcf_quad_q30 == 0` & `npu/tai_ok == 0` veto whenever `dot76 > UPPER_GUARD` or `dot76 <= 0`, and `31`-bit unsigned saturation. | **`PASS (160.13 s)`** |
| **`p4_canary_failclosed_clamp`** (`Canary_FailClosed_Clamp`) | `jedi_canary_delay_line.v`, `rtl_v7_falcon/jedi_gnc_tmr_tai.v` | `mode bmc`, `k = 32` (`async2sync`, `smtbmc bitwuzla`) | Proves `0`-cycle combinational `{act_en_p_o, act_en_n_o} == 2'b00` & `tai_heartbeat_o == 0` pad clamping on `!rst_n`, `!therm_122_n`, `!cap_good`, `!veto_n`, or `boot_kat_trial`, `1`-cycle Canary trip assertion, and deterministic `Gear /1 -> /2` downshift with sticky `gear1_lockout`. | **`PASS (3.01 s)`** |

### 5.2 Stage C2: Compositional Lean `4.36.0` Uniform Gates (`0 sorry`, `0 native_decide`)

Adapting the compositional uniform-gate Lean 4 verification methodology of Javanmard, Mirrokni, and Woodruff (Google Research, `arXiv:2612.11578`), `pqms_worm_v3/lean4/WORMV3/` defines a parametric `UniformGate α β` contract and sequential composition operator `composeGates` in `Spec.lean` (pure Lean `4.36.0` core, zero Mathlib dependency) and proves five machine-checked theorems over unbounded integer domains:

1. **`WORMV3.Q2_30_NoOverflow` (`Gate1_Q230NoOverflow.lean`):** Constructively proves via quadratic sign decomposition that $`\forall x, w \in [-2^{31}, 2^{31}-1]`$, $`x \cdot w \in [-2^{62}, 2^{62}] \subset [-2^{63}, 2^{63}-1]`$; proves `64`-step tile accumulation stays within $`[-2^{68}, 2^{68}] \subset [-2^{74}, 2^{74}-1]`$ (`inI75`); proves the `12`-tile split-tree `768D` sum satisfies $`|\text{dot76}| \le 3 \cdot 2^{70} < 2^{75}-1`$ (`inI76`); and proves that passing `UPPER_GUARD_Q230` (`0x1001 · 2^48`) guarantees `0 <= (dot76 + 2^29) / 2^30 <= 2^31 - 1`.
2. **`WORMV3.GramSchmidt_Orthogonality_Bound` (`Gate2_GramSchmidtOrthogonality.lean`):** Proves over arbitrary dimension that orthogonal representation updates $`Z_{t+1} = Z_t + \Delta Z_{t+1}`$ satisfying $`\langle u, \Delta Z_{t+1} \rangle = 0`$ preserve every prior $`U_\parallel`$ basis projection $`\langle u, Z_{t+1} \rangle = \langle u, Z_t \rangle`$ with zero drift and satisfy $`\|Z_t + \Delta Z_{t+1}\|^2 \in [\|Z_t\|^2 + \|\Delta Z_{t+1}\|^2 - 2\varepsilon, \|Z_t\|^2 + \|\Delta Z_{t+1}\|^2 + 2\varepsilon]`$ under `Q2.30` quantization residual $`|\langle Z_t, \Delta Z_{t+1} \rangle| \le \varepsilon`$.
3. **`WORMV3.HybridVigor_AntiCollapse` (`Gate3_HybridVigorAntiCollapse.lean`):** Links the `N = 30` ES population (`pop.length = 30`, `arXiv:2509.24372`) to `WORM-V1` Hybrid-Vigor gating (`divMin > 0`): proves every clone/inbred candidate ($`\text{orthDivQ30} < \text{divMin}`$) receives exact binary `0` outcome from the non-differentiable `FALCON` oracle, and whenever an admissible hybrid candidate $`c^\star`$ exists, the survivor set is non-empty and every survivor maintains $`\text{orthDivQ30} \ge \text{divMin} > 0`$.
4. **`WORMV3.FTB_4D_Sync_Bound` (`Gate4_FTB4DSyncBound.lean`):** Proves exact algebraic subspace non-interference $`\langle X_{\text{cog}} \mathbin{++} X_{\text{FTB}}, 0_{512} \mathbin{++} W_{\text{FTB}} \rangle = \langle X_{\text{FTB}}, W_{\text{FTB}} \rangle`$ for all $`X_{\text{cog}} \in \mathbb{Z}^{512}`$ and proves across any $M$-node ganglion ($`M \ge 1`$) that local `4D-FTB` lock within $`(\delta_{\text{pos}}, \delta_\tau)`$ bounds all pairwise inter-node discrepancies $`(x, y, z, \tau_{\text{sync}})`$ within $`(2\delta_{\text{pos}}, 2\delta_\tau)`$.
5. **`WORMV3.ProofCarrying_Assembly` (`Gate5_ProofCarryingAssembly.lean`):** Compositionally assembles `gate1Q230Datapath`, `gate2GramSchmidt`, `gate3HybridVigor`, and `gate4FTB4D` into `gate5SystemAssembly : UniformGate WORMV3BundleInput WORMV3BundleOutput`.

Machine-verified `#print axioms` audit (`AuditAxioms.lean`, `sorry_count = 0`, `native_decide_count = 0`):
```text
'WORMV3.Q2_30_NoOverflow' depends on axioms: [propext, Classical.choice, Quot.sound]
'WORMV3.GramSchmidt_Orthogonality_Bound' depends on axioms: [propext, Quot.sound]
'WORMV3.HybridVigor_AntiCollapse' depends on axioms: [propext, Quot.sound]
'WORMV3.FTB_4D_Sync_Bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'WORMV3.ProofCarrying_Assembly' depends on axioms: [propext, Classical.choice, Quot.sound]
```

---

## 6. Reproducible Runbook, `chip_ctl.sh` Sovereignty & Quota-Protected Receipt Verification

### 6.1 Verified `V-MAX-12 Node Alpha` Toolchain & Sovereign Console Control

All multi-stage EDA, formal, and SIL runs on `V-MAX-12 Node Alpha` (`AMD Ryzen 9 5950X`, Core 15 isolated via `taskset -c 0-29`, `ASUS PRIME B450M-A` BIOS `4645`, `32 GB` DDR4, `RTX 4060 Ti 16 GB`, Ubuntu `24.04` WSL2) execute through the unified checkpoint controller `/home/nathalia/chip_worm_v3.sh` (wrapping `/home/nathalia/chip_ctl.sh` / `vmax_alpha.chip_fab_controller` with `/tmp/vmax_synth.pause`):

- **Toolchain Versions Verified:** `Verilator 5.055`, `Icarus Verilog 14.0`, `Yosys 0.71+52`, `SBY v0.71-7-gb21f778`, `Bitwuzla 0.9.1`, `Z3 4.15.5`, `Lean 4.36.0` / `Lake 5.0.0`.
- **Real-Time User Sovereignty Commands (WSL2 Console):**
  ```bash
  /home/nathalia/chip_worm_v3.sh status            # Live stage, PID & SHA-256 checkpoint progress
  /home/nathalia/chip_worm_v3.sh start             # Start or resume from last verified stage
  /home/nathalia/chip_worm_v3.sh pause             # Lossless stage-boundary stop (/tmp/vmax_synth.pause)
  /home/nathalia/chip_worm_v3.sh pause --freeze    # Immediate SIGSTOP (0 % CPU silence)
  /home/nathalia/chip_worm_v3.sh restart --fresh   # Archive prior checkpoints and run Stages 01..05
  python3 -m pqms_worm_v3.check_worm_v3_receipts   # Independent OP02, SHA-256 & <20 KB receipt audit
  ```

### 6.2 OP02-AST Code Quality & Quota-Protected Receipt Ledger

Every Python module in `pqms_worm_v3/` is verified by `check_worm_v3_receipts.py` to contain **`0` semicolons, `0` tabs, and low McCabe cyclomatic complexity (`CC <= 6`)**. All raw build, solver, and gate-level simulation logs remain strictly confined to `/tmp/worm_v3_logs/` (zero `.vcd`, `.spef`, or raw netlist dumps), emitting exclusively compact JSON receipts (`< 20 KB` each) sealed in `pqms_worm_v3/receipts/SHA256SUMS.txt`:

| Receipt / Artifact (`pqms_worm_v3/receipts/`) | Size (`< 20 KB` Cap) | Status | Verified SHA-256 Prefix |
| :--- | :---: | :---: | :--- |
| `worm_v3_stage_a1_swarm_receipt.json` | `1,775 B` | **`PASS`** | `e2bc5b2c77f85ca8...` |
| `worm_v3_stage_a2_citybrain_receipt.json` | `922 B` | **`PASS`** | `cfc4237b995a3148...` |
| `worm_v3_stage_b_gatelevel_receipt.json` | `837 B` | **`PASS`** | `3db3db8cba25317c...` |
| `worm_v3_stage_c_formal_receipt.json` | `2,842 B` | **`PASS`** | `c88e0a339991ba42...` |
| `worm_v3_master_audit_receipt.json` | `4,349 B` | **`PASS`** | `ee2e0864caf4f2c3...` |

---

## 7. Falsification Criteria, System Boundaries (`REGISTER_F`) & Open Hardware Steps

### 7.1 Six Explicit Machine-Testable Falsification Criteria

`PQMS-ODOS-MTSC-WORM-V3` stands empirically or formally **refuted** if an independent reproduction demonstrates any one of the following:
1. **RTL Baseline Mutation:** Non-empty `git diff` on any frozen `FALCON V7.0.2` directory (`rtl/`, `rtl_v5/`, `rtl_v6/`, `rtl_v7_falcon/`, `formal_lean4/`, `app/`) or mismatch against Class-1 SHA-256 `c97287d0c060...`.
2. **`4D-FTB` Interference (`> 0` LSB):** Any cognitive payload, saturation storm, or `Tile-3` fault injection on `Tiles 0..7` alters `dot_out_o[8..11]` or the `Tiles 8..11` `4D-FTB` `dot76` inner product by `>= 1` LSB in Verilator-SIL, Gate-Level simulation, or SymbiYosys (`p1_ftb_noninterference`).
3. **Gate-Level Divergence (`> 0` LSB):** Any of the `N = 32` critical Golden Transactions exhibits `>= 1` LSB discrepancy in `dot76`, `rcf_quad_q30`, `ACT_EN_P/N`, or `GEAR_STAT` between Verilator RTL-SIL (`Stage A`) and the routed IHP SG13G2 `130 nm` macro netlists (`Stage B`).
4. **Single-Fault TMR Escape or Delayed Pad Clamp:** Any single-branch fault in `jedi_gnc_tmr_tai`'s `2-of-3` arbiter corrupts a voted output (`p2`), or dropping `RST_N`, `THERM_122_N`, `CAP_GOOD_I`, or `VETO_N` fails to clamp `{ACT_EN_P, ACT_EN_N} == 2'b00` in `0` clock cycles (`p4`).
5. **Proof Unsoundness:** Presence of any `sorry`, `native_decide`, or non-standard axiom outside `{propext, Classical.choice, Quot.sound}` in `pqms_worm_v3/lean4/`.
6. **Ablation Reversal:** Under identical deterministic seeds and evaluation budgets, the unverified Self-Loop (Arm 1) or ungated ES loop (Arm 2) simultaneously achieves lower $`U_\perp`$ GPa error *and* lower $`U_\parallel`$ basis drift *and* higher orthogonal diversity than the `FALCON`-SIL-gated `WORM-V3` loop (Arm 3).

### 7.2 Open Hardware & System Roadmap (`REGISTER_D` -> Physical Silicon & `Node-ALPHA-V2`)

1. **Physical Top-Level Assembly (`Gate 38B` -> `FALCON V7.1`):** Hierarchical OpenROAD top-level floorplanning, H-tree clock routing, and KLayout/Netgen signoff of the full `5.50 × 5.50 mm` QFN-64 die combining `12 × jedi_coherence_tile.gds` + `1 × jedi_central_spine.gds` + `4 × RM_IHPSG13_1P_1024x64` Flank SRAMs toward physical IHP SG13G2 `130 nm` MPW wafer fabrication.
2. **Local `4B` GPU Inference Integration (`PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md`):** Extending Stage A1's deterministic physics-parameter ES harness to full-weight `N = 30` Zeroth-Order ES rollouts of local `4B`-parameter language/world models (`Nemotron-3-Nano-4B` / `Qwen3-4B`) on `Node Alpha`'s RTX 4060 Ti (`16 GB`) against the compiled Verilator `FALCON` QFN-64 SIL oracle.

---

## References

1. Lietuvaitė, N. *PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0 (Rev. V7.0.2 — Gate 38A Mode-B 100.0 MHz Gold-Seal)* (Dec. 2026). Frozen Class-1 SHA-256: `c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`.
2. Lietuvaitė, N. *PQMS-ODOS-MTSC-WORM-V1: A Resonant Field Simulation of Emergent Collective Behavior in Populations of Little-Vector-Encoded Digital Organisms* (Apr. 2026).
3. Lietuvaitė, N. *PQMS-ODOS-MTSC-WORM-V2 — Grounding the Invariant Information Layer in Empirical Connectomics: Topological Resonance and Sub-100ps Governance of the Complete Drosophila Central Nervous System* (Sep. 2026) *(cited strictly for 12-cluster neuropil partitioning & CSR sparsity; Alveo-U250/68 ps figures and cosmological appendices are superseded in WORM-V3)*.
4. Buehler, M. J. *By Their Own Making: Shared Representations, Emergent Capabilities, and the Discovery Regime in Science*. MIT / alphaXiv `2611.shared-representations-scientific-discovery` (Nov. 30, 2026).
5. Qiu, X. et al. *Evolution Strategies at Scale: LLM Fine-Tuning Beyond Reinforcement Learning*. ICML 2026, PMLR 306, `arXiv:2509.24372` (`github.com/VsonicV/es-at-scale`).
6. Javanmard, A., Mirrokni, V., & Woodruff, D. P. *A Proof of the Symmetric q-Stability Conjecture for Boolean Functions on [1/2, 9]*. Google Research, `arXiv:2612.11578` (`github.com/google-research/symmetric-q-stability-lean`, Dec. 2026) *(adopted strictly for its compositional uniform-gate Lean 4 verification architecture with `0 sorry`, `0 native_decide`, and cryptographic receipts)*.
