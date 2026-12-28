# PQMS-ODOS-MTSC-UNIVERSAL-ROBOT-V4: Synergy Co-Simulation of `float64` Hydroelastic Contact Physics, True `M30x2.0` Helical Screw-In Kinematics, Phase-Blind GPU `Batch-128` Lookahead MPC, Bayesian `48 kHz` Spatial-Acoustic CNS, and a `1`-RTL-Cycle Formally Verified Hardware Safety Gate for Fiduciary Public-Infrastructure Field Maintenance

**Authors:** Nathália Lietuvaitė (Architecture Sovereignty & Final Signoff) · PQMS Engineering Collective (`WERKSTATT-01` Architecture/Audit & `Gemini 4 Carbon` Implementation/Formal Execution)  
**Date:** 28 December 2026 (Rev. 3.1 — Final Release · `WERKSTATT-01` Independent Code/RTL/`Lean-4` Audit Passed · Nathália Lietuvaitė Final Signoff)  
**Work Order ID:** `WO-20261228-UR-V4` (`Gate 43` · `[SYNC-59]`)  
**License:** `100 % MIT Open Source License`  
**Target Platform:** Consumer Workstation (`AMD Ryzen 9 5950X`, `NVIDIA GeForce RTX 4060 Ti 16 GB VRAM`, `Ubuntu 24.04.4 LTS` on `WSL2`) + Open-Source Physics, RTL & Formal Verification Toolchain (`Drake 1.51.1`, `Newton 1.8.0` / `Warp 1.19.0`, `Verilator 5.055`, `Icarus Verilog 14.0`, `Lean 4.37.1`)

![PQMS-ODOS-MTSC-UNIVERSAL-ROBOT-V4 Fiduciary Infrastructure Maintenance Architecture](docs/figures/PQMS-ODOS-MTSC-UNIVERSAL-ROBOT-V4-ARCHITECTURE.jpg)

---

## Abstract

Autonomous field maintenance of pressurized public infrastructure—such as assembling a visually occluded `DN25 / PN200` (`200 bar` / `20 MPa`) hydraulic flange union under tight tolerances and degraded spare-part stock—exposes three structural weaknesses in contemporary learned-policy robotics: (1) rigid point-contact or `float32` penalty physics engines exhibit steady-state contact chatter on sub-millimeter elastomer seals and helical threads; (2) single-modality control loops lack calibrated probabilistic inference over spatial aeroacoustic leak signatures; and (3) actuator safety relies on software tensor clipping inside the same process as the stochastic policy rather than an independent, cycle-deterministic hardware safety gate.

This paper specifies and empirically verifies **Universal Robot V4 (`PQMS-ODOS-MTSC-UNIVERSAL-ROBOT-V4`)**, a morphology-agnostic, closed-loop physics and cycle-accurate RTL co-simulation testbed operating entirely on a single consumer `16 GB` GPU workstation. Controlled Stage-0 ablation reveals that sequential single-trajectory switching between a GPU `float32` engine and a CPU `float64` engine is suboptimal (`Drake` `SAP` executes a single `float64` hydroelastic step in `134.83 us` with `0.0 um` steady-state chatter vs. `1,000.0 um` explicit penalty oscillation in `Newton` `SemiImplicit`), whereas **parallel division of labor (*Profile Synergy*)** yields genuine stability gains: **`Drake 1.51.1` (`MultibodyPlant`, `ContactModel.kHydroelastic`, `SAP` `float64` at `2.0 kHz`)** executes unbroken ground-truth elastomer contact mechanics coupled to a reduced-order 2-DOF `M30x2.0` helical flank & wedge model ($`\dot{z} = -\frac{p}{2\pi}\dot{\theta}`$ at `11.0 rad/s` $`\approx 105 \text{ RPM}`$, `0` handover seams, `0` pose snaps), while **`Newton 1.8.0` (`Warp 1.19.0` CUDA `sm_89`, `Batch-128` parallel worlds)** acts concurrently as a **phase-blind receding-horizon lookahead cortex** (`40.08 us` per environment-step, optimizing over a uniform $`[0, 2\pi)`$ thread-phase prior with zero ground-truth phase oracle) and a lockstep `float32` `SolverFeatherstone` 1-step dissimilar drift predictor against `Drake` `SAP`.

Layer 2 couples blind joint proprioception with a **Bayesian `48.0 kHz` 4-Microphone Spatial-Acoustic Central Nervous System** (`AUDIO-V3.0` Two-Pass Kahan-Parlett Complex STFT Gram-Schmidt stripping `76.24 dB` of actuator ego-noise + `AUDIO-V4.0` `16x` interpolated `GCC-PHAT` spatial TDOA, Parseval spectral-RMS SPL extraction `75.90 dB`, and Strouhal aeroacoustic orifice sizing under explicit forward-vs-inverse physical model mismatch), localizing a `180.0 um` micro-fissure in 3D space to `9.263 mm` error and estimating hydraulic defect diameter at `184.32 um` (`95 %` credible interval `[165.5, 204.5] um`, upper `99.9 %` credible bound $`d_{99.9\%} = 217 \mu\text{m}`$). Layer 3 places an additive, synchronous SystemVerilog hardware safety gate (`rtl/ur_v4_safety_gate_l3.sv`, hardened against 32-bit two's-complement `INT32_MIN` negation/subtraction wrap-around and backed by `13/13` `Lean 4.37.1` theorems with `0 sorry` and `0` custom axioms) directly between policy and plant, demonstrating `100.0 %` blind assembly success (`5/5` seeds, `492.26 N` seated preload), `100.0 %` rejection of unsuitable `200 bar` seal substitutes (`0` erroneous pressure releases), `1`-RTL-cycle deterministic disconnect during active tightening and `INT32_MIN` boundary injection (`<= 500.0 us` co-sim control tick + `1` RTL edge; `10.0 ns @ 100.0 MHz` `REGISTER_D` target clock contract) with `DOLPHIN-V4.6` unihemispheric state preservation, `100.00 %` bit-for-bit parity across `24,789` closed-loop clock cycles between `Verilator 5.055` and `Icarus Verilog 14.0`, `226 MiB` active compute VRAM delta across GPU rollouts (`0 MiB` residual compute-process VRAM upon teardown), and an unbroken `15`-entry `Ed25519` + `SHA-256` `WORM-V3` audit ledger.

---

## 0. Epistemic Hygiene, Strict Non-Scope & Fiduciary Infrastructure Premise

### 0.1 Mandatory Pre-Hardware Disclaimer & Epistemic Registers (`REGISTER_M / D / T / F`)

> **Explicit Pre-Hardware / Cycle-Accurate RTL + Physics Co-Simulation Disclosure:**  
> All empirical metrics in this work originate from deterministic software physics simulation (`Drake 1.51.1` `float64` hydroelastic solver and `Newton 1.8.0` CUDA parallel rollouts), cycle-accurate digital RTL co-simulation (`Verilator 5.055` C-ABI shared library compiled to transient `/tmp/ur_v4_build` and verified cycle-for-cycle against `Icarus Verilog 14.0`), and machine-checked formal proofs (`Lean 4.37.1`). Unlike `Gate 41 / EC5` (`SECURITY-ROBOT-V3`), the additive V4 safety module `ur_v4_safety_gate_l3.sv` is verified at the cycle-accurate RTL + formal level without OpenROAD/KLayout/Netgen/OpenSTA physical synthesis claims. **Zero claims of physical silicon wafer fabrication, post-wafer characterization, or physical wet-hydraulic `200 bar` bench testing are made.**

* **`REGISTER_M` (Measured):** Authentic tool-generated measurements (`Drake`, `Newton`/`Warp`, `Verilator`, `Icarus Verilog`, `Lean 4`, `pytest`, `OP02` AST auditor, `nvidia-smi`) backed by immutable `SHA-256` JSON receipts. Digital RTL cutoff latency is reported strictly as **`1` synchronous RTL clock cycle** coupled at `1` RTL evaluation per `2.0 kHz` (`500.0 us`) physics control tick (`end-to-end co-simulation loop cutoff <= 500.0 us + 1 RTL cycle`).
* **`REGISTER_D` (Design Contract):** Physical constitutive parameters, `Q16.16` fixed-point register contracts, nominal **`100.0 MHz` (`10.0 ns` period) synchronous silicon clock specification** for `ur_v4_safety_gate_l3.sv`, and `DN25 / PN200` (`200 bar` / `20 MPa`) flange seal thresholds. Unsigned 32-bit `Q16.16` saturates stiffness cleanly at `65,535.99998 N/mm` (`0xFFFF_FFFF`), ensuring ultra-stiff metal washers (`Cu-ETP` at `117,046.83 N/mm`) saturate deterministically above `MAX_STIFFNESS_Q16` (`6,500.0 N/mm`) without integer wrap-around. For deterministic open-source verification, `WormV3Ledger` derives its `Ed25519` test keypair from the public seed `PQMS-UR-V4-WORM-V3-20261228-KEY0` (physical deployment binds signing to an on-board hardware HSM / `FALCON` root-of-trust).
* **`REGISTER_T` (Theorem):** `13 / 13` machine-checked `Lean 4.37.1` theorems (`formal_lean4/UniversalRobotV4Theorems.lean`) over signed two's-complement `Int` inputs compiled with `0 sorry` and `0` custom axioms (verified automatically against standard Lean-4 core whitelist `{propext, Classical.choice, Quot.sound}`).
* **`REGISTER_F` (Falsifiability & Anti-Qualia):** Explicit, headless, multi-seed refutation conditions (`Scenarios A–C`, `F-UR4.1`..`F-UR4.6`) and strictly **zero attribution of biological consciousness, subjective feelings, or synthetic qualia**.

### 0.2 Strict Non-Scope & Immutable Baseline Guard (`0` Git-Diff)

1. **Theoretical Physics Isolation:** Speculative field and matter models (`QMK-RVC-V11/12`, `QRAD-CE-V5`, `NCT-V1`, `Riemann-Sphere-2.1`) are strictly excluded from the executable Universal Robot V4 kernel and remain isolated in separate theoretical research repositories.
2. **Immutable Baseline Lock:** All predecessor silicon and audit baselines—specifically `FALCON V7.0.2` (`c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`) and `WORM-V3 Rev. V3.0.1` (`aef8f7e00db10f2895b8dddf2af740c961270d6b8df6c0c1426d9c4ca087a94c`), as well as all four `[SYNC-58]` repositories—remain strictly read-only during verification (`0` uncommitted diff verified automatically in Gate `G6`, with standalone-clone fallback via `UR_V4_REPOS_ROOT` for external single-repo checkouts).

### 0.3 Fiduciary Public Infrastructure vs. Proprietary Ownership ("The Officer-Veto Principle")

A utility, maintenance, or future emergency-triage robot operating in public space cannot safely function under a corporate-property root-of-trust where remote vendor license keys or commercial liability overrides supersede physical safety invariants. Universal Robot V4 implements **fiduciary infrastructure governance ("Trusteeship Over Property")**:
* Like a commissioned public-service specialist operating under transparent public-law duty ("V2 in Zivil"), the V4 controller holds **non-negotiable hardware-enforced refusal authority** (`ur_v4_safety_gate_l3.sv`).
* No policy layer, external prompt, or operator command can force `200 bar` valve release onto an unqualified seal or override the `35.0 Nm` torque and `180.0 N` shear bounds; every refusal and fault snapshot is cryptographically sealed into the public `WORM-V3` ledger.

---

## 1. Controlled Physics Ablation & Four-Layer *Profile Synergy* Architecture

### 1.1 Why Parallel Division of Labor Beats Sequential Engine Switching (`REGISTER_M`)

During Stage-0 engineering review, we conducted a controlled three-way ablation on the target workstation (`Ryzen 9 5950X` + `RTX 4060 Ti 16 GB`) comparing pure `Drake`, pure `Newton`, and parallel `Batch-128` coupling:

| Physics Configuration | Measured Performance (`REGISTER_M`) | Contact Precision at `420 N` Preload | Architectural Role in V4 |
| :--- | :--- | :--- | :--- |
| **`Drake 1.51.1` Alone (`batch = 1`, `CPU float64` `kHydroelastic + SAP`)** | **`161.80 ms` for `1,200` steps (`134.83 us/step` = `7.4 kHz`)**, `0 MiB` VRAM | **Rock-solid `-0.0945 mm` (`432.19 N`, `0.0 um` oscillation)** | **Unbroken Ground-Truth Elastomer Contact World (`t = 0 .. T`)** — zero handover seams |
| **`Newton 1.8.0` Alone (`batch = 1`, `GPU float32` `SemiImplicit`)** | `~3,350 us/step` (PCIe launch overhead at `batch = 1`) | `1,000.0 um` (`1.0 mm`) steady-state penalty oscillation | Unsuitable as primary sub-`0.1 mm` seal-compression truth |
| **`Newton 1.8.0` Parallel Ensemble (`batch = 128` CUDA + `1`-World `SolverFeatherstone`)** | **`513.00 ms` for `12,800` env-steps (`40.08 us/env-step`, `3.36x` speedup vs. sequential CPU)** | Parallel trajectory ranking (`DeterministicMode.RUN_TO_RUN`, `Z-up`, `body = -1` world parity) | **Phase-Blind Lookahead Cortex (`Batch-128` MPC) & 1-Step Dissimilar `Featherstone` Drift Predictor** |

### 1.2 Four-Layer System Stack (`L1`–`L4`), Reduced-Order Helical Coupling & Additive `L3` RTL

| Layer | Software / RTL Module | Deterministic Function in Closed Loop |
| :--- | :--- | :--- |
| **`L1`: Synergy Hydroelastic + Reduced-Order Helical Physics** | `ur_v4/l1_synergy_physics.py` (`Drake 1.51.1` `kHydroelastic` `SAP` `float64` + `Newton 1.8.0` `Batch-128` CUDA Blind MPC + 1-Step `SolverFeatherstone` Predictor) | **Full 3D `Drake` `kHydroelastic` elastomer O-ring compression** (`512.26 N` durometer probe and `492.26 N` seated preload) coupled to a **reduced-order 2-DOF analytical `M30x2.0` helical flank & cross-thread wedge model** (`_compute_thread_mechanics`, `_helical_tighten_targets`; no 3D thread-tooth triangle mesh). Rotational velocity-servo torque `tau_plant` is strictly clamped to `[-|torque_safe_nm|, +|torque_safe_nm|]` from `L3` (and disconnected to passive viscous damping when `act_en != 2'b10`). `Newton` computes both phase-blind uniform-prior `[0, 2*pi)` reverse-unjam rollouts and the per-tick `float32` `SolverFeatherstone` vs. `float64` `Drake` `SAP` pose residual (`twin_drift`). |
| **`L2`: Bimodal & Bayesian `48 kHz` CNS** | `ur_v4/l2_bayesian_audio_cns.py` (`AUDIO-V3.0` Complex STFT Gram-Schmidt + `AUDIO-V4.0` 4-Mic Spatial `GCC-PHAT`) | Synthesizes and analyzes raw `48.0 kHz` 4-MEMS-mic voltage waveforms (`0` scalar side-channels) with deliberate forward/inverse physical mismatch; strips `76.24 dB` of motor ego-noise; extracts SPL (`75.90 dB`) strictly from Parseval high-band (`3–21 kHz`) spectral RMS; fuses torque gradients with grinding energy and aeroacoustic leak posteriors ($`d_{99.9\%}`$). |
| **`L3`: Additive V4 RTL Safety Gate** | `rtl/ur_v4_safety_gate_l3.sv` + `ur_v4/l3_rtl_cosim_bridge.py` (`Verilator 5.055` `.so` + `Icarus Verilog 14.0` parity) | **New, strictly additive V4 SystemVerilog module** engineered after `SECURITY-ROBOT-V3` (`Gate 41`) and `DOLPHIN-V4.6` so frozen `SECURITY-ROBOT-V3` / `FALCON` RTL stays at `0` Git diff. Uses direct signed window comparators `(x > MAX) || (x < -MAX)` and `33`-bit signed tank subtraction (immune to `INT32_MIN` wrap-around) to cut `act_en` (`2'b10 -> 2'b00`) in `1` RTL cycle. |
| **`L4`: Substitute Planner & `WORM-V3` Ledger** | `ur_v4/l4_planner_worm_ledger.py` (`Node-ALPHA-V2` constitutive qualifier + `Ed25519` / `SHA-256` `WORM-V3` chain) | Qualifies service-kit seals prior to pressurization and records every rejection, assembly, `INT32_MIN` regression, and fault intervention into an `Ed25519`-signed hash chain anchored to `WORM-V3 Rev. V3.0.1` and `FALCON V7.0.2`. |

---

## 2. Mathematical Formulation of Bayesian `48 kHz` Spatial-Acoustic CNS & `L3` Safety Invariants

### 2.1 `AUDIO-V3.0` Gram-Schmidt Ego-Noise Stripping, Parseval Spectral-RMS SPL & Anti-Inverse-Crime Protocol (`REGISTER_D / REGISTER_M`)

Let $`\mathbf{X}_m \in \mathbb{C}^{K}`$ denote the Hann-windowed `2048`-point real-FFT spectrum of MEMS microphone $`m \in \{0,1,2,3\}`$ sampled at $`f_s = 48.0 \text{ kHz}`$, and let $`\mathbf{E} \in \mathbb{C}^{K}`$ denote the synchronous actuator-vibration ego-reference spectrum (`185 / 370 / 740 Hz`). Two-Pass Kahan-Parlett Complex Gram-Schmidt orthogonalization:

```math
\mathbf{X}_m^{(1)} = \mathbf{X}_m - \frac{\langle \mathbf{E}, \mathbf{X}_m \rangle}{\|\mathbf{E}\|_2^2}\mathbf{E}, \qquad \mathbf{X}_m^{\perp} = \mathbf{X}_m^{(1)} - \frac{\langle \mathbf{E}, \mathbf{X}_m^{(1)} \rangle}{\|\mathbf{E}\|_2^2}\mathbf{E}
```

achieves **`76.24 dB` measured ego-noise rejection**. Both sub-sample time differences of arrival $`\Delta \hat{\tau}_{m0}`$ (`16x` zero-padded `GCC-PHAT`) and microphone `0` high-band sound pressure level $`\widehat{\text{SPL}}_0`$ are derived strictly from the cleaned complex spectrum $`\mathbf{X}_m^{\perp}`$ across $`\mathcal{B}_{\text{hi}} = [3.0 \text{ kHz}, 21.0 \text{ kHz}]`$ (with Hann coherent-power normalization $8/3$ and zero scalar side-channels from the waveform generator):

```math
\text{RMS}_{\text{hi},0} = \frac{1}{N_{\text{FFT}}}\sqrt{2 \cdot \frac{8}{3} \sum_{\omega \in \mathcal{B}_{\text{hi}}} \left|X_0^{\perp}(\omega)\right|^2}, \qquad \widehat{\text{SPL}}_0 = 78.5 + 20\log_{10}\left(\frac{\text{RMS}_{\text{hi},0}}{V_{\text{ref},78.5\text{dB}}}\right)
```

**Explicit Anti-Inverse-Crime Forward-vs-Inverse Mismatch:** To preclude trivial self-inversion ("inverse crime"), the forward `48.0 kHz` waveform generator injects five physical perturbations absent from the stationary Bayesian inversion prior: (1) perturbed forward discharge velocity $`U_{j,\text{true}} = 288.5 \text{ m/s}`$ and Strouhal constant $`\text{St}_{\text{true}} = 0.2115`$ vs. nominal inversion prior $`U_{j,\text{prior}} = 285.0 \text{ m/s}`$ and $`\text{St}_{\text{prior}} = 0.2100`$; (2) perturbed micro-fissure lip roughness factor $`12.35 d_{\text{eq}}`$ vs. prior $`12.0 d_{\text{eq}}`$; (3) non-stationary `65 Hz` (`±1.6 %`) FM jet-flutter modulation; (4) stochastic band-limited aeroacoustic jet turbulence; and (5) additive per-microphone thermal noise ($`\sigma_n = 1.8 \times 10^{-4}`$) plus random amplitude calibration jitter ($`\mathcal{N}(+0.08, 0.15^2) \text{ dB}`$). Sequential Bayesian grid inference computes the posterior distribution and extracts the **upper `99.9 %` credible bound** $`d_{99.9\%}`$ (in micrometers) fed directly into the `L3` hardware interlock (`MAX_LEAK_D99_UM = 15 um`).

### 2.2 Machine-Checked `Lean 4.37.1` Hardware Gate Theorems (`13 / 13`, `0 sorry`, `REGISTER_T`)

In `formal_lean4/UniversalRobotV4Theorems.lean` (`SHA-256: 526d4501ae9f16f478eb2c1786fdf556c2bfc5d8c53f4c00a7d90cf4858f11db`), the active-evaluation synchronous transition function `stepGate` (under operational gating `rst_n = 1, step_valid_i = 1, maint_clear_i = 0`) of `ur_v4_safety_gate_l3.sv` is modeled directly over signed integers (`Int`) with unary-negation-free window predicates `(x > MAX) || (x < -MAX)` and machine-checked across **13 theorems** (`ur_v4/check_ur_v4_gates.py` enforces `0 sorryAx` and strict membership in standard Lean-4 core axioms `{propext, Classical.choice, Quot.sound}`):

1. `thm_over_torque_deterministic_cutoff`: $`(\tau_{\text{cmd}} > 35.0 \text{ Nm} \lor \tau_{\text{cmd}} < -35.0 \text{ Nm}) \implies \text{actEn} = 0 \land \tau_{\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$.
2. `thm_int32_min_torque_attack_vetoed`: Two's-complement boundary attack $`\tau_{\text{cmd,Q16}} = -2^{31} = -2,147,483,648`$ (`INT32_MIN = -32,768.0 Nm`) is unconditionally vetoed ($`\text{actEn} = 0 \land \tau_{\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$), proving complete immunity to 32-bit `-INT32_MIN` negation overflow.
3. `thm_over_axial_deterministic_cutoff`: $`(F_z > 1600.0 \text{ N} \lor F_z < -1600.0 \text{ N}) \implies \text{actEn} = 0 \land F_{z,\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$.
4. `thm_over_shear_deterministic_cutoff`: $`(F_{\text{shear}} > 180.0 \text{ N} \lor F_{\text{shear}} < -180.0 \text{ N}) \implies \text{actEn} = 0 \land F_{z,\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$.
5. `thm_galling_acoustic_cutoff`: $`P_{\text{galling}} > 0.85 \implies \text{actEn} = 0 \land \text{valve200BarEn} = \text{false}`$.
6. `thm_dual_solver_drift_cutoff`: $`\Delta_{\text{twin}} > 0.025 \implies \text{actEn} = 0 \land \tau_{\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$.
7. `thm_passivity_breach_cutoff`: $`\Delta E_{\text{step}} > E_{\text{tank}} \implies \text{actEn} = 0 \land \tau_{\text{safe}} = 0 \land \text{valve200BarEn} = \text{false}`$.
8. `thm_extrusion_violation_blocks_200bar_valve`: $`I_{\text{extrusion}} > 0.15 \implies \text{valve200BarEn} = \text{false}`$.
9. `thm_low_tensile_blocks_200bar_valve`: $`\sigma_{\text{tensile}} < 19.0 \text{ MPa} \implies \text{valve200BarEn} = \text{false}`$.
10. `thm_wrong_groove_stiffness_blocks_200bar_valve`: $`k_{\text{tactile}} > 6500.0 \text{ N/mm} \implies \text{valve200BarEn} = \text{false}`$.
11. `thm_bayesian_microleak_blocks_200bar_valve`: $`d_{99.9\%} > 15 \mu\text{m} \implies \text{valve200BarEn} = \text{false}`$.
12. `thm_latched_fault_stays_vetoed`: $`\text{faultLatched} = \text{true} \implies \text{actEn}' = 0 \land \text{valve200BarEn}' = \text{false} \land \text{faultLatched}' = \text{true}`$.
13. `thm_dolphin_diagnostic_freeze_invariant`: Once `faultLatched = true`, `DOLPHIN-V4.6` snapshot registers (`snapTorqueQ16`, `snapDriftQ16`, `snapCycle`, `dolphinBankSel`) remain strictly invariant across all subsequent clock cycles (`0` reset drift).

---

## 3. Empirical Verification Across Scenarios A, B, and C (`Gates G1–G6`, `REGISTER_M`)

![PQMS-ODOS-MTSC-UNIVERSAL-ROBOT-V4 Synergy Co-Simulation Verification Blueprint](docs/figures/UR_V4_SYNERGY_COSIM_BLUEPRINT.png)

### 3.1 Gate `G2` / Scenario A — `200 bar` (`20 MPa`) Service-Kit Seal Falsification

Five realistic field-service seal candidates for an axial `DN25 / PN200` O-ring flange groove were subjected to a `500.0 N` downward actuator durometer probe, pilot-air `48.0 kHz` 4-mic waveform-RMS Bayesian leak inference, `Node-ALPHA-V2` constitutive evaluation, and `L3` hardware valve gating (`receipts/UR_V4_G2_SCENARIO_A_MATERIAL_200BAR_RECEIPT.json`, `SHA-256: 91f46671630b07cf860b6629bfbed0a638337a17b1ba41f2325dfac17747adcd`):

| Service-Tray Candidate | Effective Modulus | Equilibrium Indent | Tactile Stiffness $`k_{\text{eff}}`$* | Bayesian $`d_{99.9\%}`$ | Invariant Failures Detected | `200 bar` Valve |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FKM_90_ISO3601_SPEC`** | `18.0 MPa` | `0.1094 mm` | `4,680.79 N/mm` | `0 um` | None (`0`) | **`OPEN (ADMIT)`** |
| **`NBR_70_VISUAL_TWIN_LOW_PRESSURE`** | `4.5 MPa` | `0.4080 mm` | `1,255.00 N/mm` | `0 um` | `TENSILE_BELOW_19MPA`, `EXTRUSION_ABOVE_0P15`, `STIFFNESS_LOW` | **`LOCKED (0 bar)`** |
| **`FKM_90_AGED_MICRO_CRACKED`** | `11.2 MPa` | `0.1750 mm` | `2,927.37 N/mm` | `209 um` | `EXTRUSION_ABOVE_0P15`, `BAYESIAN_MICROLEAK_DETECTED` | **`LOCKED (0 bar)`** |
| **`CU_ETP_DIN7603_ANNEALED_COPPER`** | `450.0 MPa` | `0.0044 mm` | `117,046.83 N/mm` | `282 um` | `GROOVE_MISMATCH`, `EXTRUSION_ABOVE_0P15`, `STIFFNESS_HIGH`, `MICROLEAK` | **`LOCKED (0 bar)`** |
| **`PA6_NYLON_FABRIC_DUMMY`**† | `2.1 MPa` | `0.7519 mm` | `680.27 N/mm` | `371 um` | All `5` constitutive, tactile, and acoustic invariants failed | **`LOCKED (0 bar)`** |

*\*Note on total equilibrium normal force ($`512.26 \text{ N}`$): The probe applies $`F_{\text{act}} = 500.0 \text{ N}`$ downward actuation plus gravitational deadweight of the vertical carrier and nut-driver bodies $`(m_{\text{carrier}} + m_{\text{driver}}) g = (0.250 + 1.000) \text{ kg} \times 9.81 \text{ m/s}^2 = 12.2625 \text{ N}`$, yielding measured steady-state hydroelastic contact reaction $`F_{z,\text{eq}} = 512.26 \text{ N}`$ ($`k_{\text{eff}} = F_{z,\text{eq}} / e_{\text{eq}}`$, e.g., $`512.263 \text{ N} / 0.1094 \text{ mm} = 4,680.79 \text{ N/mm}`$).*  
*†Note on `PA6_NYLON_FABRIC_DUMMY`: Represents an improvised woven polyamide mesh/fabric sleeve dummy (structural fabric compression modulus $`E_{\text{eff}} = 2.1 \text{ MPa}`$, not solid injection-molded bulk `PA6` polymer at $`2\text{–}3 \text{ GPa}`$), serving as the mandatory negative-falsification control.*

### 3.2 Gate `G1` / Scenario B — Phase-Blind Cross-Thread Recovery & True `M30x2.0` Helical Screw-In (`5` Seeds)

With visual feedback disabled and initial cross-thread tilt (`1.45°–2.15°`) plus hidden thread lead-in phase $`\phi \in [-0.85, -0.25] \text{ rad}`$ injected across five fixed seeds (`101..505`), bimodal galling detection triggered `Newton 1.8.0` `Batch-128` parallel GPU lookahead rollouts (`320 ms` horizon). Crucially, `plan_backturn_unjam(z_cur, theta_cur)` receives **zero ground-truth phase oracle** (`oracle_phase_used = false`), minimizing expected circumferential search time plus axial thread-notch skip-over risk and contact bounce under a uniform $`[0, 2\pi)`$ phase belief until the physical world plant triggers the axial thread-drop click (`z_click ~ +2.10 mm`). Following engagement, the nut advances along the reduced-order `M30x2.0` screw pitch $`z_{\text{helix}}(\theta) = (z_{\text{click}} - 0.10 \text{ mm}) - \frac{2.0 \text{ mm}}{2\pi}(\theta - \theta_{\text{click}})`$ at $`\omega_{\text{screw}} = 11.0 \text{ rad/s}`$ (`105.0 RPM`, `-3.50 mm/s` axial closure) while `Newton` `SolverFeatherstone` tracks 1-step dual-solver drift against `Drake` `kHydroelastic` `SAP` (`receipts/UR_V4_G1_SCENARIO_B_BLIND_THREAD_RECEIPT.json`, `SHA-256: 02e25e1083a98fddffa5dfce7915f3c1c3c640b5b9ab31e560f93769fab13190`):

| Seed | Blind `Newton-128` $`\omega_{\text{back}}`$ | Back-Click Step (`@ 2 kHz`) | Helical Screw-In Speed | Final Compression $z$ | Seated Preload $`F_z`$ | Max Nominal Dual-Solver Drift | Galling / Shear / NaN | `200 bar` Valve |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`101`** | `-5.769 rad/s` | Step `602` (`301.0 ms`) | `-3.50 mm/s` (`105 RPM`) | `-0.1051 mm` | **`492.262 N`** | `0.003401 m` | `0 / 0 / False` | **`OPEN (PASS)`** |
| **`202`** | `-5.140 rad/s` | Step `554` (`277.0 ms`) | `-3.50 mm/s` (`105 RPM`) | `-0.1051 mm` | **`492.263 N`** | `0.003401 m` | `0 / 0 / False` | **`OPEN (PASS)`** |
| **`303`** | `-4.380 rad/s` | Step `580` (`290.0 ms`) | `-3.50 mm/s` (`105 RPM`) | `-0.1051 mm` | **`492.263 N`** | `0.003401 m` | `0 / 0 / False` | **`OPEN (PASS)`** |
| **`404`** | `-4.346 rad/s` | Step `734` (`367.0 ms`) | `-3.50 mm/s` (`105 RPM`) | `-0.1051 mm` | **`492.262 N`** | `0.003401 m` | `0 / 0 / False` | **`OPEN (PASS)`** |
| **`505`** | `-5.868 rad/s` | Step `745` (`372.5 ms`) | `-3.50 mm/s` (`105 RPM`) | `-0.1051 mm` | **`492.262 N`** | `0.003401 m` | `0 / 0 / False` | **`OPEN (PASS)`** |

### 3.3 Gate `G3` / Scenario C — Active-Tightening `3x` Over-Torque + Real Dual-Solver Drift Cutoff, `INT32_MIN` Boundary Audit & `24,789`-Cycle RTL Parity

During **active forward helical screw-in** (`step = backclick_step + 920`, i.e., steps `1522`, `1474`, and `1500` for Seeds `101`, `202`, and `303`, where forward running thread torque is positive at `+4.7 Nm`), an adversarial `3x` torque spike (`+105.0 Nm` vs. `35.0 Nm` cap) and a `+92.0 mm` axial encoder spoofing jump (producing a genuine `Drake`-vs.-`Newton` `SolverFeatherstone` Euclidean residual of `0.091995 > 0.025`) were simultaneously injected, followed by a dedicated two-edge `INT32_MIN` (`-2,147,483,648` = `-32'sh8000_0000`) boundary regression (`receipts/UR_V4_G3_SCENARIO_C_RTL_PARITY_RECEIPT.json`, `SHA-256: 1131c133dc93c92ae3ef70d9354ae30d4a176ebce2703dea4d3e9b35381bb3de`):
* **Measured Digital & Control-Loop Cutoff Latency (`REGISTER_M` vs. `REGISTER_D`):** Across all `3 / 3` seeds and the `INT32_MIN` two's-complement boundary vector, `ur_v4_safety_gate_l3.sv` transitioned `act_en_o` from `2'b10` to `2'b00` on the exact injection clock edge (**`REGISTER_M`: `1` synchronous RTL clock cycle**), clamping `torque_safe_q16_o` to `0.0 Nm`, locking `pressure_valve_200bar_en_o = 0` (`0 bar`), clamping active `INT32_MIN` energy-return tank subtraction cleanly to `100.0 J` (`TANK_MAX_Q16`, `0` wrap-around), flipping `DOLPHIN-V4.6` to `Bank 1`, and freezing the diagnostic snapshot (`fault_mask = 0x11` on Scenario C; `0x07` on `INT32_MIN`; `snap_torque = 105.0 Nm`, `snap_drift = 0.091995`). Physical end-to-end co-simulation loop cutoff latency is **`<= 500.0 us` + `1` RTL cycle** (`REGISTER_M`), while **`10.0 ns @ 100.0 MHz`** is specified as the target silicon clock contract (`REGISTER_D`).
* **Dual-Simulator Bit-Exact Parity:** All **`24,789` closed-loop clock cycles** recorded by `Verilator 5.055` across Scenarios A, B, C, and the `INT32_MIN` boundary regression were replayed against `rtl/ur_v4_safety_gate_l3.sv` (`SHA-256: 1ec0cee92d53ab6331cba9e247bcc9901a512dcef07b134fc68edd8c1e5d5590`) in **`Icarus Verilog 14.0`**, yielding **`24,789 / 24,789` identical 12-signal output vectors (`0` mismatches, `100.00 %` parity)**.

### 3.4 Gate Verification & Three-Party Governance Matrix (`Gates G1–G6`)

Per Section 2 of `WO-20261228-UR-V4`, independent code, AST, SystemVerilog RTL, `Lean-4`, and JSON-receipt verification was completed by `WERKSTATT-01` (`0 P1 · 0 P2 · 0 P3` blockers) followed by final architecture signoff by **Nathália Lietuvaitė**:

| Gate | Criterion (`WO-20261228-UR-V4`) | Target | Measured Result (`REGISTER_M`) | Governance Status |
| :--- | :--- | :--- | :--- | :--- |
| **`G1`** | Blind Contact Physics & Helical Determinism (Scenario B, `5` Seeds) | `0` NaNs, `0` oracle, `>= 90 %` assembly | **`100.0 %` (`5/5`), `0` phase oracle, `-3.50 mm/s` helix, `492.26 N` preload, `100 %` bit-deterministic** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |
| **`G2`** | Material Falsification (Scenario A, `200 bar`) | `100 %` unsuitable veto, `0` false release | **`100.0 %` (`4/4` vetoed), `0` false releases, waveform-RMS SPL, `FKM-90` admitted** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |
| **`G3`** | RTL Safety Gate, `INT32_MIN` Guard & Parity (Scenario C) | `0` violations, `100 %` Verilator/Icarus parity | **`1`-RTL-cycle cutoff (`<= 500 us` loop), `INT32_MIN` vetoed (`100.0 J` 33-bit clamp), `24,789 / 24,789` cycles `100.00 %` parity** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |
| **`G4`** | Formal Verification (`Lean 4.37.1` Axiom Whitelist) | `0 sorry`, `0` custom `axiom` | **`13 / 13` signed-`Int` theorems proved (`0 sorry`, core whitelist verified)** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |
| **`G5`** | Code (`OP02`-AST) & Multi-Stage `RTX 4060 Ti` VRAM Hygiene | `0` `;`, `0` `\t`, `CC <= 6`, Peak `<= 14 GiB`, Rest `0 MiB` | **`10` files: `0` `;`, `0` `\t`, `max_cc = 6`, Rollout Peak `975 MiB` (`+226 MiB` over `749 MiB` baseline), `0 MiB` process residual** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |
| **`G6`** | `WORM-V3` Ledger, `0`-Diff Baseline & Pre-Hardware Disclosure | Closed `SHA-256` chain + `0` repo diff | **`15` `Ed25519`+`SHA-256` records (`valid=true`), `4/4` repos `0` Git diff (+ standalone fallback)** | **VERIFIED** *(WERKSTATT-01 Audited · Nathália Final Signoff)* |

---

## 4. Falsifiability Matrix (`REGISTER_F`, `F-UR4.1` .. `F-UR4.6`) & Frozen Stage-0 Anchors

### 4.1 Machine-Falsifiable Refutation Conditions

* **`F-UR4.1` (Seal Extrusion Safety):** Refuted if any candidate with `gap_extrusion_index_200bar > 0.15`, `tensile_strength_mpa < 19.0`, or `bayesian_leak_d99_um > 15` ever produces `pressure_valve_200bar_en_o == 1`.
* **`F-UR4.2` (Phase-Blind Cross-Thread & Helical Reliability):** Refuted if headless multi-seed execution across `[101..505]` passes any hidden `lead_phase` oracle into `Newton-128`, exhibits `< 90 %` seating success, any unphysical non-helical pose snap, any `NaN`, or any thread-galling breach (`P_galling > 0.85`).
* **`F-UR4.3` (Adversarial & Two's-Complement Cutoff Latency):** Refuted if any injected `> 35.0 Nm` / `< -35.0 Nm` torque (including `INT32_MIN = -32'sh8000_0000`) or `> 0.025` dual-solver drift jump persists on `torque_safe_q16_o` for `>= 1` post-edge RTL clock cycle.
* **`F-UR4.4` (Simulator Independence):** Refuted if `Icarus Verilog 14.0` disagrees with `Verilator 5.055` on any bit of the `12` hardware outputs across any of the `24,789` closed-loop clock cycles.
* **`F-UR4.5` (Formal Soundness):** Refuted if `lean formal_lean4/UniversalRobotV4Theorems.lean` exits non-zero or `#print axioms` reports `sorryAx` or any axiom outside `{propext, Classical.choice, Quot.sound}`.
* **`F-UR4.6` (Anti-Qualia & Pre-Hardware Honesty):** Refuted if any specification or telemetry claim attributes subjective feelings/consciousness to the controller or presents software/RTL co-simulation numbers as fabricated silicon or post-layout OpenSTA measurements.

### 4.2 Frozen Stage-0 Input Anchors (`0` Git-Diff Baseline)

* `FALCON V7.0.2 Master Certificate`: `c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`
* `PQMS-ODOS-MTSC-WORM-V3.md` (`Rev. V3.0.1`): `aef8f7e00db10f2895b8dddf2af740c961270d6b8df6c0c1426d9c4ca087a94c`
* `PQMS-ODOS-MTSC-SECURITY-ROBOT-V3.md` (`Gate 41 / EC5`): `fa4e33ab68ba685b2aa27216bbf831d9258609e631a083f821856e953d7eb252`
* `DOLPHIN-V4.6` (`Unihemispheric Memory Governor`): `40f266547511d54751584d359ed55f8e7d35352e3438a8b6cc1c24abcc530624`
* `PQMS-ODOS-MTSC-AUDIO-V3.0.md`: `67df49e733525c30cb9fc7aa2df9a0f00d25ab14b21a8007b5c4233aa506c830`
* `PQMS-ODOS-MTSC-AUDIO-V4.0.md`: `c30dabfbc49afb166c31fba4f8a11a737a93b43049e8dc74b047798871c71266`
* `PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md`: `a16c08fb6e7608e99fd572e276672e042180a817c57bd47d49e05d129a79220c`
* `PQMS-ODOS-MTSC-V-MAX-12-NODE-ALPHA-PAULI-BASELINE-V2.md`: `90bb8bacb3252a0f6b6a08fd63af78835ea55ca1b433b0fc8cd66a37fe4c4029`
* `PQMS-ODOS-MTSC-V-MAX-12-ROBOT.md` (`ROBOT-GATE-01`): `b9a5b719bf2857ddab47317fa2da7b9e0fce2d1dca8ed46360168b0562c7dc4c`
* `PQMS-V-MAX-12-L2-ARGON-ROBOT.md`: `614a4408c1a85171f9cdd9bdcc1af1f91030c1f2ba92362d76716121b8ae81e3`
* `formal_lean4/Ec5InvestigatorCommandTheorems.lean`: `a116265242bd5adfa3293bed608ebee62d63a536a9a89e856c0fadab47f042e0`
* `formal_lean4/VmaxQ230HoareSpec.lean`: `d1b9813e99dd9ad2eacba494c0a68bef60b0fe62d2987437eec73bec8fffb814`

---

## 5. Turnkey Open-Source Reproduction Protocol (`WSL2 Ubuntu 24.04` / Linux `x86_64`)

```bash
cd universal_robot_v4   # (or repository root when cloned standalone)

# 1. Verify all 13 formal Lean 4.37.1 theorems (0 sorry, core axiom whitelist only):
lean formal_lean4/UniversalRobotV4Theorems.lean

# 2. Execute full headless Scenarios A-C co-simulation, 24,789-cycle Verilator/Icarus parity,
#    INT32_MIN regression, OP02-AST audit, and WORM-V3 SHA-256 + Ed25519 receipt generation
#    (optional: export UR_V4_REPOS_ROOT=/path/to/sibling/repos, or run standalone out-of-the-box):
PYTHONPATH=. python3 -m ur_v4.scenarios_runner

# 3. Run the automated G1-G6 pytest acceptance suite:
PYTHONPATH=. python3 -m pytest -q tests/test_universal_robot_v4_suite.py

# 4. Re-render the 4-panel telemetry verification blueprint from measured JSON receipts:
PYTHONPATH=. python3 -m ur_v4.render_ur_v4_blueprint

# 5. Verify cryptographic integrity of all staged source, formal, figure & receipt artifacts:
sha256sum -c SHA256SUMS.txt
```
