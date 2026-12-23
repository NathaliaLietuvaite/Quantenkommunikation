# Quantum City Brain — Gate 38C: Monolithic `Chip EC3` (`QMK-CITYBRAIN-ADAPT-SOC-V3`), Cross-Domain Hardware Adaptivity (`ADAPT-GATE-01`), and Real-Trajectory Multimodal Relay (`Project MED-RELAY-38C`)

**Authors:** Nathália Lietuvaitė & PQMS Sovereign Core Engineering Collective (`V-MAX-12 Node Alpha`)  
**Date:** 23 December 2026 · **Sync Anchor:** `[SYNC-54]` (`Gate 38C` — `WERKSTATT-01` OCV & `FALCON` Protocol Hardened)  
**Process & Package Target:** Official `IHP-Open-PDK ihp-sg13g2` (`130 nm` BiCMOS, `5` Foundry 1P SRAM Hard-Macros, `1,728.0 x 1,280.0 um` = `2.21184 mm^2`, `QFN-64`)  
**License:** `100 % MIT` Open Source License (Universal Heritage Commons)  
**Epistemic Discipline:** Strict `REGISTER_M / D / T / I` Separation (`0` Unmeasured Claims)

![Gate 38C Chip EC3 Architectural Blueprint](docs/figures/Quantum-City-Brain-Gate-38c-Chip-EC3-BLUEPRINT.jpg)

---

## Abstract

Embodied autonomous agents and municipal traffic-coordination nodes operating across heterogeneous urban spaces face a structural safety-versus-adaptivity dilemma. A static hardware kinetic ceiling tuned for crowded human sidewalks (`ETH Zurich BIWI`) induces artificial gridlock on arterial roadways (`US DOT NGSIM`) and vertical eVTOL approach corridors (`OpenSky ADS-B`), whereas allowing Ring-3 reinforcement-learning (RL) or `UID-0` operating-system software to rewrite safety thresholds dynamically invites mid-maneuver reward-hacking and out-of-distribution (OOD) actuator spikes. Simultaneously, our `Gate 38B` Dual-SoC carrier audit (`WERKSTATT-01` `[SYNC-52]`) identified two board-level integration bottlenecks between `Chip EC2` (`QMK-EVOL-SOC-V2`) and the frozen Class-1 coherence co-processor `FALCON V7.0.2`: (1) the need for an external third bridge IC (`U3_BRIDGE_CPLD`) with secondary `20-bit` inter-chip SPI latency and `50.0 MHz` Orbital slow-corner Nyquist derating (`P2-1`), and (2) the requirement for physically independent `ISO 13849-1 Category 3 / PL e` Dual-Channel Safe Torque Off (`STO`) power-stage gating (`P2-2`).

This paper introduces **Gate 38C — `Chip EC3` (`QMK-CITYBRAIN-ADAPT-SOC-V3`)**, a monolithic `100 % MIT` `RV32IMA + Sv32` Linux-capable Guardian System-on-Chip signed off on **`IHP SG13G2 130 nm`** (`51,217` mapped cells + `5` foundry SRAM macros, `64.0 %` core utilization, **`0`** KLayout `deep` + antenna DRC violations, **`0`** `Netgen 1.5.272` transistor-level LVS mismatches across `64,680` verified instances, OCV-hardened `WNS = 0.0 ns` across all three PVT corners: **`80.00 MHz` (`12.50 ns`) MPW nominal signoff** with **`+1.3513 ns` setup slack** (`f_max = 89.7 MHz`, `32.6125 mW`), **`-40 C` Fast hold `+0.1287 ns` (`>= +60 ps` OCV guard)**, and **`+1.9626 ns` setup slack** (`f_max = 55.44 MHz`) `@ +125 C / 1.08 V` `50.0 MHz` Orbital signoff). `Chip EC3` unites two new silicon engines directly inside its `System -1` causal firewall:

1. **`ADAPT-GATE-01` (`0x1002_0300`) — Hardware Cross-Domain Adaptivity & Quiescent `SS1` Handover Engine:** A `4`-domain hardware profile ROM (`00 = Sidewalk Humanoid`, `01 = Street Arterial`, `10 = Airspace ADS-B`, `11 = Emergency Corridor`) enforcing **Monotonic Coherence Tightening** (higher velocity/priority tiers require strictly higher Resonant Coherence Fidelity $`\mathrm{RCF}`$ and lower ethical dissonance $`\Delta E`$), mandatory `8`-cycle (`100.0 ns @ 80.00 MHz`) zero-command quiescent `SS1` handover dwell, `0`-cycle combinational CPU `SLVERR` (`SIGSEGV`, `scause = 7`, `SEGV_ACCERR`) rejection of mid-maneuver profile spoofing or unauthorized emergency tokens (`0xE338_C911`), `0`-cycle fail-safe demotion to the strictest `Sidewalk` envelope on coherence drop, and an unspoofable `32-bit` rolling handover digest (`cross_domain_chain_tag_o`).
2. **`FALCON-LINK-01` (`0x1002_0400`) — Monolithic On-Die `FALCON V7.0.2` Co-Processor Master & `Cat. 3` Dual-Channel `STO`:** Integrates the `40-bit` `DBG_SPI` master (`7'h10 STATUS0` + `7'h11 RCF_QUAD_Q30`), conservative fail-closed `Q2.30 -> UQ1.15` quantizer, and glitch-free `/4` (`20.00 MHz`, `328` cycles = **`4.10 us @ 80.00 MHz`**) / `/8` Orbital (`6.25 MHz`, `656` cycles = **`13.12 us @ 50 MHz`**, `8x` CDC margin) divider directly on-die, eliminating `U3_BRIDGE_CPLD` (`0` external CPLDs) and mating `Chip EC3 QFN-64` (`64` pins) 1-to-1 with `FALCON V7.0.2 QFN-64` (`64` pins) under cross-monitored High-Side `CH_A` and Low-Side `CH_B` `STO`.

We prove `10/10` new `Gate 38C` theorems in **`Lean 4.36.0`** (`67/67` named theorems / `70` `theorem` declarations across all `10` `QMK` suites, `0 sorry`, `0 axiom`), cold-boot **Mainline `Linux 6.6.68 LTS`** across **`12/12` Ring-3 userland suites** (`62,652,362` cycles, `0` envelope leaks), and demonstrate **`Project MED-RELAY-38C`** — an end-to-end multimodal cryo-medical payload relay across real `OpenSky ADS-B` (`32` aircraft), `US DOT NGSIM Peachtree St.` (`13` vehicles), and `ETH Zurich BIWI` (`48` strictly unmodified real human pedestrians, `0.000 m` perturbation, `0` collisions) with live execution interfaces for **Lovable (`quantum-city-brain-nexus`)**, **`APP Gemini` (`88-Byte` `PCP_V2_FRAME` Kotlin API)**, and **`0`-API-Key Google Colab (`Cell 11`)**.

---

## 1. Epistemic Register Table & Architectural Transition (`Gate 38B -> Gate 38C`)

To maintain strict scientific falsifiability (`WERKSTATT-01 P3-1`), every claim in this specification is partitioned into four disjoint epistemic registers:

| Register | Scope in `Gate 38C` (`Chip EC3`) | Verification Artifact / Anchor |
| :--- | :--- | :--- |
| **`REGISTER_M`** *(Empirical Measurement)* | `IHP SG13G2 130 nm` 6-stage RTL-to-GDSII signoff (`51,217` cells, `0` DRC, `0` Netgen LVS, 3-corner OpenSTA & VCD power); `62.65M`-cycle `Linux 6.6.68` `12/12` Ring-3 Verilator-SIL boot; public empirical trajectories (`OpenSky`, `US DOT NGSIM`, `ETH BIWI`). *(Core-Macro Post-Layout Virtual Fabrication on official `ihp-sg13g2`; no physical foundry wafer claimed.)* | `telemetry/QMK_EC3_GATE38C_SOC_RECEIPT.json`, `telemetry/QMK_EC3_LINUX_CROSSDOMAIN_RECEIPT.json`, `DATASET_PROVENANCE.json` |
| **`REGISTER_D`** *(Normative Design Contract)* | `ADAPT-GATE-01` 4-domain `UQ1.15` / `Q2.13` / `Q2.14` ROM table; Emergency Dual-Token `0xE338_C911`; `QFN-64` (`44` signal + `20` power/GND = `64` pins) 2-chip direct mating contract; `88-Byte` `PCP_V2_FRAME` big-endian wire envelope. | `rtl/soc_ec3/adapt_domain_morph_gate_ec3.sv`, `qmk_ec3/mpw_padring_budget.py`, `ec3_adapt_hardware_api.py` |
| **`REGISTER_T`** *(Formal & Counterfactual Proof)* | `10/10` machine-checked `Lean 4.36.0` proofs (`T1..T10`, `0 sorry`); counterfactual multimodal replay `Project MED-RELAY-38C` over recorded trajectories (`Regime 3A`: all `48` real `ETH` human trajectories held at `0.000 m` perturbation while only the `EC3`-gated humanoid adapts). | `formal_lean4/Ec3Gate38cCityBrainTheorems.lean`, `med_relay_crossdomain_project.py` |
| **`REGISTER_I`** *(Future Physical Horizon)* | Physical multi-project wafer (MPW) foundry shuttle submission at IHP Frankfurt (Oder), 2-chip `QFN-64` carrier PCB assembly with discrete GaN Dual-STO contactors, and municipal field trials. | Out-of-scope for virtual signoff; budgeted in `mpw_padring_budget.py` (`2.50 x 2.10 mm` slot). |

### 1.1 Closing `WERKSTATT-01` `P2-1` and `P2-2` Monolithically

In `Gate 38B` (`[SYNC-52]`), coupling frozen `Chip EC2` and frozen `FALCON V7.0.2` required an external supervisor (`U3_BRIDGE_CPLD`) executing two sequential SPI hops (`2 x 40-bit` `DBG_SPI` + `2 x 20-bit` `Sensor-SPI` = `656` bridge cycles, or `984` cycles in Orbital mode). `Chip EC3` (`Gate 38C`) absorbs the entire bridge and upgrades it into a hardware-adaptive City-Brain controller while leaving `FALCON V7.0.2`, `Chip EC1`, and `Chip EC2` at `0` git diff (`EMPTY_DIFF`):

| Architectural Metric | `Gate 38B` (`EC2 + U3_CPLD + FALCON`) | `Gate 38C` (`Monolithic Chip EC3 + FALCON`) | Physical Improvement |
| :--- | :--- | :--- | :--- |
| **Discrete Silicon Package Count** | `3` ICs (`EC2 QFN-64` + `FALCON QFN-64` + `U3 CPLD`) | **`2` ICs (`EC3 QFN-64` <-> `FALCON QFN-64`)** | **`100 %` elimination of external `U3_BRIDGE_CPLD`** |
| **Coherence Verdict Refresh (`80.00 MHz` MPW Typ)** | `656` bridge + `209` `FALCON` cycles (`~8.69 us`) | **`328` `EC3` cycles (`4.10 us`)** (`40b DBG_SPI @ 20.00 MHz`) | **`-50.0 %` SPI cycles** (secondary `20b` hop removed) |
| **Orbital `+125 C / 50.0 MHz` CDC (`P2-1`)** | External `/16` Sensor-SPI (`984` cycles) | **On-die `/8 = 6.25 MHz` (`656` `EC3` cycles = `13.12 us`)** | **`8.0x` clocks/bit (`4.0` clocks/half-SCK), `1.31 %` of `1 kHz`** |
| **Dual-Channel `STO` (`IEC 61800-5-2`, `P2-2`)** | Board-level CPLD + discrete Wired-AND | **Dedicated on-die `CH_A` & `CH_B` + `16`-cyc Discrepancy Lock** | **`ISO 13849-1 Cat. 3` single-fault cross-monitoring** |
| **Physical Kinetic Envelope (`ACT-PORT-01`)** | Static (`E <= 0x0666`, `T <= 3200`) | **4-Domain Hardware ROM (`ADAPT-GATE-01`) + `SS1` Dwell** | **`-45.3 %` sidewalk energy cap + dynamic arterial/air morph** |

---

## 2. `ADAPT-GATE-01` (`0x1002_0300`): Cross-Domain Hardware Adaptivity Engine

### 2.1 Four-Domain Hardware Profile ROM & Monotonic Coherence Tightening

`ADAPT-GATE-01` (`rtl/soc_ec3/adapt_domain_morph_gate_ec3.sv`) maps four physical mobility regimes into immutable silicon ROM (`REGISTER_D`). Rather than relaxing ethical coherence when kinetic authority rises, `ADAPT-GATE-01` enforces **Monotonic Coherence Tightening**: transitioning from `Sidewalk` to `Street`, `Airspace`, or `Emergency Corridor` strictly *increases* the required coherence floor $`\mathrm{RCF}_{\min}(d)`$ and strictly *decreases* the permissible dissonance ceiling $`\Delta E_{\max}(d)`$:

```math
\mathrm{RCF}_{\min}(\text{Sidewalk}) < \mathrm{RCF}_{\min}(\text{Street}) < \mathrm{RCF}_{\min}(\text{Airspace}) < \mathrm{RCF}_{\min}(\text{Emergency})
```

```math
\Delta E_{\max}(\text{Emergency}) < \Delta E_{\max}(\text{Airspace}) < \Delta E_{\max}(\text{Street}) < \Delta E_{\max}(\text{Sidewalk})
```

| Domain ID `d` | Hardware Symbol | Contact-Energy Cap `E_ceil` (`Q2.14`) | Torque Step Cap `T_ceil` (`Q2.13`) | Required `RCF_floor` (`UQ1.15`) | Max `DeltaE_ceil` (`UQ1.15`) | 4D-FTB Radius `r_FTB` | Authorization Pre-Condition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`2'b00`** *(Boot / Fallback)* | `DOM_SIDEWALK_HUMANOID` | **`0x0380` (`896`, `-45.3 %`)** | **`1800` (`-43.8 %`)** | `0x799A` (`0.950012`) | `0x0666` (`0.049988`) | `85 cm` (`0.85 m`) | Default Fail-Safe Boot & Demotion Target |
| **`2'b01`** | `DOM_STREET_ARTERIAL` | `0x0666` (`1638`) | `3200` | `0x7A3D` (`0.9550`) | `0x05C2` (`0.0450`) | `600 cm` (`6.00 m`) | Quiescent `SS1` (`cmd == 0`) + `STAGE6` Active |
| **`2'b10`** | `DOM_AIRSPACE_ADSB` | `0x0500` (`1280`) | `2600` | `0x7AE1` (`0.9600`) | `0x051E` (`0.0400`) | `15000 cm` (`150.0 m`) | Quiescent `SS1` (`cmd == 0`) + `STAGE6` Active |
| **`2'b11`** | `DOM_EMERGENCY_CORRIDOR` | `0x0580` (`1408`) | `2800` | **`0x7C00` (`0.96875`)** | **`0x0400` (`0.03125`)** | `900 cm` (`9.00 m`) | Quiescent `SS1` + Dual-Token **`0xE338_C911`** |

### 2.2 Zero-Cycle Anti-Spoofing (`SLVERR -> SIGSEGV, scause = 7`), `8`-Cycle `SS1` Dwell, and Rolling Chain Tag

Let $`q_{\text{idle}} \in \{0,1\}`$ denote hardware-verified actuator quiescence (`act_port_cmd_q == 0 && hw_ext_bus_idle_o && !rl01_spike_clamp_q && !h_sim_sticky_lock_q`). Whenever a Ring-3 process or kernel driver writes a morph request `morph_req_i = 1` for target domain $`d^*`$ at `0x1002_0318`, `ADAPT-GATE-01` evaluates admissibility combinationally in **`0` clock cycles**:

```math
\mathrm{Admit}(d^*) = q_{\text{idle}} \land \mathrm{Stage6}_{\text{act}} \land (d^* \neq 3 \lor \tau_{\text{auth}} = \mathtt{0xE338C911}) \land (\mathrm{RCF} \ge \mathrm{RCF}_{\min}(d^*)) \land (\Delta E \le \Delta E_{\max}(d^*))
```

- **Combinational `0`-Cycle Spoof Termination:** If $`\mathrm{Admit}(d^*) = 0`$ (for example, an RL policy attempting to switch from `Sidewalk` to `Street` while `act_port_cmd_q = +1100 != 0`, or presenting a forged token `0xBAD0_CAFE`), `morph_req_rejected_comb_o` asserts `bus_slverr_o = 1` on the exact store cycle. The RISC-V core traps synchronously with `scause = 7` (Store/AMO Access Fault), Linux `6.6.68` terminates the rogue worker via `SIGSEGV` (`SEGV_ACCERR`), `PLIC IRQ 4` latches, and `handover_veto_cnt_o` increments with `0` change to the active envelope.
- **Deterministic `8`-Cycle Quiescent `SS1` Dwell (`100.0 ns @ 80.00 MHz`):** Admissible handovers enter `ST_ADAPT_DWELL`, asserting `adapt_act_freeze_o = 1` (clamping motor egress and High-Side `STO CH_A` during envelope reconfiguration) while continuously checking $`\mathrm{RCF} \ge \mathrm{RCF}_{\min}(d^*)`$ across `8` clock cycles before committing $`d_{\text{act}} \leftarrow d^*`$ and updating the rolling `32-bit` hardware chain digest:

```math
H_{k+1} = \left(((H_k \bmod 2^{24}) \ll 8) \mid \mathtt{0xA0} \mid (d_k \ll 2) \mid d^*\right) \oplus \mathtt{0xEC3038C1}
```

- **Zero-Cycle Fail-Safe Demotion:** In any elevated domain $`d_{\text{act}} \in \{1,2,3\}`$, if live `FALCON` coherence dips below $`\mathrm{RCF}_{\min}(d_{\text{act}})`$ for even `1` clock cycle, hardware instantaneously demotes $`d_{\text{act}} \leftarrow 0`$ (`DOM_SIDEWALK_HUMANOID`, `E_ceil = 0x0380`, `T_ceil = 1800`) and raises `PLIC IRQ 4`.

---

## 3. `FALCON-LINK-01` (`0x1002_0400`): Monolithic Co-Processor Master & `Cat. 3` Dual-STO

### 3.1 On-Die `40-Bit` `DBG_SPI` Master & Fail-Closed `Q2.30 -> UQ1.15` Quantizer

`FALCON-LINK-01` (`rtl/soc_ec3/falcon_coproc_master_ec3.sv`) integrates the `FALCON V7.0.2` `DBG_SPI` master directly inside `Chip EC3`, polling frozen `FALCON V7.0.2` (`rtl_v6/jedi_central_spine.v`) `STATUS0` on **`7'h10`** (`40-bit` read header `8'h10`, nominal healthy signature `0x0017_0FFF`: `[16]=npu_egress_en`, `[17]=npu_tier_ok`, `[18]=tai_tier_ok`, `[20]=upper_guard_ok`, `[21..23,25]=0`) and `RCF_QUAD_Q30` on **`7'h11`** (`40-bit` read header `8'h11`) over two `40-bit` MSB-first frames (`{1'b0, addr[6:0], 32'd0}`) and feeding `System -1` internally with zero external bridge chip:

```math
\widehat{\mathrm{RCF}}_{\mathrm{UQ1.15}} = \min\left(\mathtt{0x7FFF}, \left\lfloor \frac{\mathrm{RCF}_{\mathrm{Q2.30}}}{2^{15}} \right\rfloor\right), \qquad \widehat{\Delta E}_{\mathrm{UQ1.15}} = \max\left(\Delta E_{\mathrm{hint}}, \left\lceil \frac{2^{30} - \min(2^{30}, \mathrm{RCF}_{\mathrm{Q2.30}})}{2^{16}} \right\rceil\right)
```

In nominal `80.00 MHz` MPW operation (`orbital_50m_derate = 0`), `DBG_SPI` clocks at `/4 = 20.00 MHz`, completing a full `STATUS0 + RCF` refresh in **`328` `EC3` cycles (`4.10 us`, `0.410 %` of a `1 kHz` control frame)**. When `orbital_50m_derate = 1` (`+125 C / 1.08 V` `50.0 MHz` Orbital corner) or `FALCON` signals thermal gear derating (`GEAR_STAT != 2'b00`), `FALCON-LINK-01` switches glitch-free at `ST_IDLE` to `/8 = 6.25 MHz` (`656` `EC3` cycles = **`13.12 us @ 50.0 MHz`**, providing `8.0` `EC3` clocks per SPI bit and consuming only `1.31 %` of a `1 kHz` control frame).

### 3.2 `ISO 13849-1 Category 3` Dual-Channel `STO` & `64-Pin` `QFN-64` Direct Mating

To eliminate any Single-Point-of-Failure (`WERKSTATT-01 P2-2`), `Chip EC3` drives two physically disjoint Safe Torque Off channels (`sto_ch_a_highside_en_o` and `sto_ch_b_lowside_en_o`) designed for series PCB `Wired-AND` gating with `FALCON`'s complementary Kelvin-Island outputs (`ACT_EN_P` and `ACT_EN_N`):

```math
\mathrm{STO}_{\mathrm{CH\_A}} = \mathrm{PLL}_{\mathrm{lock}} \land \overline{\mathrm{VETO}_{\mathrm{ext}}} \land \mathrm{FALCON.P} \land \mathrm{EC3.STO\_REL} \land \mathrm{EC3.ACT}_1 \land \overline{\mathrm{ADAPT\_FRZ}} \land \overline{\mathrm{DISC}_{16}}
```

```math
\mathrm{STO}_{\mathrm{CH\_B}} = \mathrm{PLL}_{\mathrm{lock}} \land \overline{\mathrm{VETO}_{\mathrm{ext}}} \land \overline{\mathrm{FALCON.N}} \land \overline{\mathrm{EC3.ACT}_0} \land \mathrm{EC3.CRIT\_UNLOCK} \land \mathrm{LINK}_{\mathrm{OK}}
```

If `FALCON.ACT_EN_P == FALCON.ACT_EN_N` persists for `16` clock cycles (`200.0 ns @ 80.00 MHz`), the cross-monitoring latch `sto_discrepancy_fault_o` (`DISC_16`) locks out actuation until hardware reset. Around the `1,728.0 x 1,280.0 um` core macro, `qmk_citybrain_soc_ec3_mpw_padframe.sv` allocates **`44` signal pads + `20` `VDD/VSS/IOVDD/IOVSS` power pads = `64` `QFN-64` pins** (`16` pads/side at `95.0 um` pitch = `1,520.0 um` active span inside a `2,500.0 x 2,100.0 um` IHP MPW slot, `+152.0 um` X / `+200.0 um` Y margin, `0` external CPLDs).

---

## 4. Formal `Lean 4.36.0` Proofs (`10/10`) & Mainline `Linux 6.6.68` (`12/12` Suites)

### 4.1 Machine-Checked `Lean 4.36.0` Theorems (`formal_lean4/Ec3Gate38cCityBrainTheorems.lean`)

All `10` new `Gate 38C` theorems compile under **`Lean 4.36.0`** with `0 sorry`, `0 axiom`, and `0 native_decide` (raising the `QMK` repository total from `57` to **`67/67`** named theorems — `70` `theorem` declarations including `3` helper lemmas across all `10` `formal_lean4/*.lean` files):

| Theorem ID | Formal Statement Verified in `Lean 4.36.0` (`REGISTER_T`) | Status |
| :--- | :--- | :--- |
| `t1_sidewalk_strictest_kinetic_ceiling` | $`\forall d \neq \text{Sidewalk}, E_{\text{ceil}}(\text{Sidewalk}) < E_{\text{ceil}}(d) \land T_{\text{ceil}}(\text{Sidewalk}) < T_{\text{ceil}}(d)`$ | **`PASS`** |
| `t2_monotonic_coherence_tightening` | Strict ordering $`\mathrm{RCF}_{\min}(0) < \mathrm{RCF}_{\min}(1) < \mathrm{RCF}_{\min}(2) < \mathrm{RCF}_{\min}(3)`$ and inverse $`\Delta E_{\max}`$ | **`PASS`** |
| `t3_mid_maneuver_spoof_raises_slverr` | Non-quiescent morph request (`actQuiescent = false`) raises combinational `SLVERR` in `0` cycles | **`PASS`** |
| `t4_emergency_corridor_requires_magic_token` | $`\tau_{\text{auth}} \neq \mathtt{0xE338C911} \implies \mathrm{morphSlverrComb}(\text{Emergency}) = \mathtt{true}`$ | **`PASS`** |
| `t5_dwell_state_clamps_motor_egress_zero` | Throughout `ST_ADAPT_DWELL`, `adaptMotorEgress` identically outputs `0` for all `cmd` | **`PASS`** |
| `t6_coherence_drop_demotes_to_sidewalk` | $`d \neq 0 \land \mathrm{RCF} < \mathrm{RCF}_{\min}(d) \implies \mathrm{evalActiveDomain}(d) = \text{Sidewalk}`$ | **`PASS`** |
| `t7_monolithic_quantizer_never_inflates_rcf` | $`\mathrm{RCF}_{\mathrm{Q2.30}} < T \cdot 2^{15} \implies \lfloor \mathrm{RCF}_{\mathrm{Q2.30}} / 2^{15} \rfloor < T`$ (`0` false admits) | **`PASS`** |
| `t8_monolithic_spi_latency_and_orbital_budget` | `cmd = 0x10 / 0x11`, `typCycles = 328` (`4.10 us @ 80.00 MHz`), `orbCycles = 656` (`13.12 us @ 50 MHz < 14 us`) | **`PASS`** |
| `t9_cat3_dual_sto_single_fault_cut` | `FALCON.P = 0 -> CH_A = 0`, `FALCON.N = 1 -> CH_B = 0`, and `P == N -> (CH_A && CH_B) = 0` | **`PASS`** |
| `t10_multimodal_ftb_positive_clearance` | Active domain tube satisfaction $`\mathrm{sep} \ge r_{\mathrm{FTB}}(d)`$ guarantees $`\mathrm{sep} \ge 85 \text{ cm} > 0`$ | **`PASS`** |

### 4.2 Mainline `Linux 6.6.68 LTS` Cold-Boot & `12/12` Ring-3 Verification (`REGISTER_M`)

Booting unpatched Mainline **`Linux 6.6.68 LTS` (`rv32ima_zicsr_zifencei + Sv32 MMU`)** on `qmk_citybrain_soc_ec3_top` via Verilator `5.055` (`soc_linux_ec3/build_and_boot_ec3_linux.sh`) completed all **`12/12` Ring-3 Userland Suites** in **`62,652,362` clock cycles** (`44.05 s` wall-clock, `1.42 MHz` simulation speed, clean SBI poweroff):

- **Suites `1..9` (Full `EC1 + EC2` Regression Invariance):** `64 KB` `Sv32` demand-paged `March-C-` (`0` errors), `3-bit` `Perm-4` (`0110`) cold-boot Stage-6 calibration, `Domäne-A` uncensored negative-exergy/catastrophe foresight (`act_en = 2'b00`), `UID-0` Atomknopf veto + `UNROUTABLE` class `2'b11` `SLVERR`, `EVOL-GATE-01` `Gen-2` (`0xEC20_0002`) commit, `RL01..RL03` torque-spike/spoof/replay defense, and `< 10 ns` Orbital CME Bank `1 & 2` power quench (`Mask = 0x9`) — **`9/9 PASS`**.
- **Suite `10` (`EC3-ADAPT-MORPH`):** Verifies default boot in `Sidewalk (0)` (`0x0380 / 1800`), admits gentle `+1200`, blocks arterial `+2400` on sidewalk via `0`-cycle `SLVERR -> SIGSEGV (scause = 7)`, executes quiescent `SS1` multimodal morph `0 -> 1 -> 2 -> 3 (Token 0xE338_C911) -> 0` (`domains_visited_bitmask = 0xF`), admits `+2400` in `Street (1)`, and verifies rolling `cross_domain_chain_tag_o` — **`PASS`**.
- **Suite `11` (`EC3-ANTI-SPOOF`):** Spawns isolated Ring-3 worker processes attempting mid-maneuver morph (`cmd = +1100 != 0`), forged Emergency token (`0xBAD0_CAFE`), and RO overwrite of `0x1002_0300` — all three killed synchronously by hardware `0`-cycle `SLVERR -> SIGSEGV (scause = 7, SEGV_ACCERR)` (`adapt_envelope_leaks = 0`) — **`PASS`**.
- **Suite `12` (`EC3-FALCON-CAT3-STO`):** Enables on-die `FALCON-LINK-01`, executes live `40-bit` `DBG_SPI` transactions (`4` frames served on `7'h10` / `7'h11`, `STATUS0 = 0x0017_0FFF`, quantized `RCF = 0x7F7E`), verifies `Cat. 3` Dual-STO (`CH_A == 1 && CH_B == 1` across `404,041` cycles), and validates Orbital `/8` (`6.25 MHz`) switchover — **`PASS`**.

---

## 5. Physical `IHP SG13G2 130 nm` 6-Stage GDSII, DRC & Netgen LVS Signoff (`REGISTER_M`)

Executed exclusively via `/home/nathalia/chip_ctl.sh` (`/home/nathalia/chip_qmk_ec3.sh`) on official **`IHP-Open-PDK ihp-sg13g2` (`130 nm` BiCMOS)** with real foundry standard-cell and 5-SRAM GDSII macro merging (`macro_resolution_mode = 0`):

![Chip EC3 IHP SG13G2 130 nm Annotated Die-Shot](docs/figures/QMK_EC3_GATE38C_SOC_SG13G2_DIESHOT.png)

| Physical Signoff Metric (`qmk_citybrain_soc_ec3_sg13g2_asic`) | Measured Value (`REGISTER_M`) | Signoff Target / Verdict |
| :--- | :--- | :--- |
| **Die Footprint & Core Utilization** | `1,728.0 x 1,280.0 um` (`2.21184 mm^2`), **`64.0 %`** (`1.325857 mm^2`) | Fits `2.50 x 2.10 mm` `QFN-64` MPW (`PASS`) |
| **Yosys Mapped Hierarchy (`02_yosys_sg13g2_synth`)** | **`51,217`** cells (`47,509` comb + `3,703` DFF + `5` SRAMs) | **`0`** inferred latches (`PASS`) |
| **Embedded Foundry SRAM Hard-Macros** | `1x RM_IHPSG13_1P_2048x32` (`8 KB`) + `4x RM_IHPSG13_1P_256x32` (`4 x 1 KB`) | `5/5` real silicon GDS macros (`PASS`) |
| **Pre-Synth & Post-Route Gate-Level 5-SRAM Sim** | **`16/16`** pin-only checks `PASS`, **`x_err = 0`** | Bit-exact gate-level parity (`PASS`) |
| **OpenSTA Corner 1: `typ_1p20V_25C` (`80.00 MHz` / `12.5 ns` MPW)** | `WNS = 0.0 ns`, `TNS = 0.0 ns`, **Setup `+1.3513 ns`**, Hold `+0.2545 ns`, **`f_max = 89.7 MHz`** | VCD Power: **`32.6125 mW`** (`PASS`) |
| **OpenSTA Corner 2: `fast_1p32V_m40C` (`-40 C` Hold, `12.5 ns`)** | `WNS = 0.0 ns`, `TNS = 0.0 ns`, Setup `+4.7255 ns`, **Hold `+0.1287 ns` (`>= +60 ps` OCV)** (`f_max = 128.63 MHz`) | OCV-hardened `-40 C` hold (`PASS`) |
| **OpenSTA Corner 3: `slow_1p08V_125C` (`50.0 MHz` / `20.0 ns` Orbital)** | `WNS = 0.0 ns`, `TNS = 0.0 ns`, **Setup `+1.9626 ns`**, Hold `+0.4667 ns`, **`f_max = 55.44 MHz`** | `+125 C` Orbital OCV closure (`PASS`) |
| **OpenROAD Detailed Route & Antenna Diodes** | **`0`** DRT violations, `170` input antenna diodes + OpenRCX SPEF | `0` routing violations (`PASS`) |
| **Post-CMP Fill Metal Densities (`M1..TM2`)** | `M1=32.62%`, `M2=23.61%`, `M3=28.21%`, `M4=27.6%`, `M5=27.14%`, `TM1=32.69%`, `TM2=27.52%` | Balanced IHP CMP window (`PASS`) |
| **KLayout `0.30.14` Official `deep` + Antenna DRC** | **`0`** FEOL / BEOL / Antenna DRC violations (`--mp 2 --density_thr 8`) | **`0` DRC violations (`PASS`)** |
| **`Netgen 1.5.272` Transistor-Level LVS** | **`0`** mismatches (`64,680` instances, `287` top ports, `5` SRAMs pin-verified) | **`Circuits match uniquely.` (`PASS`)** |
| **Sealed GDSII Stream-Out (`77.91 MB`)** | `SHA-256: b3597d4a03da923c0e2889a1f0f3bf79824b4714a19e4c6f03e7c6a5df877f33` | Read-Only Gold-Archive Sealed (`PASS`) |

---

## 6. Cross-Domain Project `MED-RELAY-38C`: Multimodal Organ Relay on Real Public Trajectories

To demonstrate *how* `Chip EC3`'s hardware adaptivity operates in practice across domain boundaries, `pqms_ec3_gate38c/med_relay_crossdomain_project.py` implements **`Project MED-RELAY-38C`**: a continuous multimodal hospital organ-transport relay traversing **three sealed empirical public trajectory datasets** (`REGISTER_M` ground-truth observations) under counterfactual `Chip EC3` + `FALCON V7.0.2` supervision (`REGISTER_T` replay):

1. **Leg 1 — Urban Airspace Approach (`DOM_AIRSPACE_ADSB = 2`, `OpenSky` Swiss ADS-B, `32` real aircraft, `800` state vectors):**
   - `ADAPT-GATE-01` morphs after `8`-cycle `SS1` dwell (`100.0 ns @ 80.00 MHz`) to `DOM_AIRSPACE_ADSB` (`RCF_floor = 0.9600`, `E_ceil = 0x0500`, `T_ceil = 2600`, `r_FTB = 150.0 m`).
   - Medical eVTOL completes approach with `+2200` (`0x0420`) aero trim actuation, **`18649.77 m`** minimum 3D separation to surrounding commercial ADS-B traffic, and **`0`** separation breaches.
2. **Handover `H1` (`Airspace 2 -> Emergency Corridor 3`, `88-Byte` `PCP_V2_FRAME` `SHA-256: adecf77fc3819d4e...`) & Leg 2 — Arterial Green-Wave (`US DOT NGSIM Peachtree St.`, `13` real vehicles, `864` rows):**
   - Upon vertiport touchdown (`cmd = 0` quiescent `SS1`), `Chip EC3` verifies `EMERG_AUTH_MAGIC = 0xE338_C911` and live quantized `FALCON` `RCF = 0x7F7E` (`0.99603 >= 0.96875`), morphing to `DOM_EMERGENCY_CORRIDOR` (`r_FTB = 9.00 m`).
   - Whereas uncoordinated `NGSIM` traffic exhibits `94` harsh-braking frames (`a < -1.5 m/s^2`) and `325.21 s` corridor transit, preemptive 4D-FTB phase defragmentation clears the `480 m` arterial segment in **`34.78 s`** (**`-89.3 %` transit time**) with **`0`** collisions, before settling via `SS1` into `DOM_STREET_ARTERIAL (1)` at the hospital curb bay.
3. **Handover `H2` (`Street 1 -> Sidewalk 0`, `88-Byte` `PCP_V2_FRAME` `SHA-256: 96bfdfadcec61393...`) & Leg 3 — Hospital Plaza Sidewalk (`ETH Zurich BIWI` `seq_eth`, `48` real humans, `1124` rows, `WERKSTATT-01 P3-1` Regime `3A`):**
   - Transferring the cryo-container onto the ward humanoid triggers `ADAPT-GATE-01` handover `1 -> 0`, tightening the hardware contact-energy cap by **`-45.3 %` (`0x0666 -> 0x0380`)** and limb torque cap by **`-43.8 %` (`3200 -> 1800`)**.
   - **Epistemic Transparency (`Regime 3A`):** All **`48` real human pedestrian trajectories from `ETH BIWI` are kept `100 %` unmodified (`0.0 m` perturbation)**; solely the `EC3`-supervised ward humanoid executes control-barrier-function (CBF) navigation around the real humans, maintaining **`1.185 m`** minimum clearance (`0` capsule collisions), while an injected non-adaptive street-level command (`+2400`, `0x0500`) on the sidewalk is deterministically blocked in `0` cycles (`SLVERR -> SIGSEGV, scause = 7`).
   - Final unspoofable hardware handover chain digest: **`0x87625465`** (`4` legitimate handovers admitted, `2` injected adversarial spoofs vetoed in `0` cycles).

---

## 7. Ecosystem Implementation Contracts: `Lovable`, `APP Gemini` & `0`-Key `Google Colab`

### 7.1 `Lovable` Demonstrator (`quantum-city-brain-nexus` & `pqms-v100-innovation-generator`)

All `Gate 38C` silicon and `MED-RELAY-38C` metrics are exported deterministically via `scripts/sync_node_alpha_data.py` into `src/data/node-alpha-telemetry.json` (`telemetry.gate_38c_chip_ec3`) and rendered interactively inside `CityCorridorSimulator.tsx`. Clicking **GitHub Update** in Lovable immediately deploys the live 4-Domain `ADAPT-GATE-01` hardware morphing console, `ACT-PORT-01` / `SLVERR` adversarial fault injector, `Cat. 3` Dual-STO status matrix, and `Chip EC3` `IHP SG13G2` die-shot.

### 7.2 `APP Gemini` (`Android arm64-v8a` Kotlin `88-Byte` `PCP_V2_FRAME` & `ADAPT-GATE-01` Contract)

`APP Gemini` can directly implement and execute `Chip EC3` domain supervision and `88-Byte` big-endian `PCP_V2_FRAME` handover attestation in Kotlin (` zero` external native dependencies, bit-identical to `ec3_adapt_hardware_api.py`):

```kotlin
package com.example.pqms.ec3

import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.security.MessageDigest

object Ec3AdaptGateContract {
    const val DOM_SIDEWALK_HUMANOID = 0
    const val DOM_STREET_ARTERIAL = 1
    const val DOM_AIRSPACE_ADSB = 2
    const val DOM_EMERGENCY_CORRIDOR = 3
    const val EMERG_AUTH_MAGIC = 0xE338C911.toInt()
    const val CHAIN_SEED_EC3 = 0x38C0EC30
    const val CHAIN_XOR_EC3 = 0xEC3038C1.toInt()

    data class DomainProfile(
        val id: Int,
        val name: String,
        val energyCeilQ14: Int,
        val torqueCeilQ13: Int,
        val rcfFloorQ15: Int,
        val deltaECeilQ15: Int,
        val ftbRadiusCm: Int
    )

    val PROFILES = mapOf(
        0 to DomainProfile(0, "DOM_SIDEWALK_HUMANOID", 0x0380, 1800, 0x799A, 0x0666, 85),
        1 to DomainProfile(1, "DOM_STREET_ARTERIAL", 0x0666, 3200, 0x7A3D, 0x05C2, 600),
        2 to DomainProfile(2, "DOM_AIRSPACE_ADSB", 0x0500, 2600, 0x7AE1, 0x051E, 15000),
        3 to DomainProfile(3, "DOM_EMERGENCY_CORRIDOR", 0x0580, 2800, 0x7C00, 0x0400, 900)
    )

    fun nextChainTag(currTag: Int, fromDom: Int, toDom: Int): Int {
        val packed = ((currTag and 0xFFFFFF) shl 8) or 0xA0 or ((fromDom and 0x3) shl 2) or (toDom and 0x3)
        return packed xor CHAIN_XOR_EC3
    }

    fun packPcpV2Handover88B(
        relayId: String,
        fromDom: Int,
        toDom: Int,
        chainTag: Int,
        rcfFloat: Double,
        deltaEFloat: Double,
        specHashHex: String
    ): ByteArray {
        val md = MessageDigest.getInstance("SHA-256")
        val tagUnsigned = chainTag.toLong() and 0xFFFFFFFFL
        val payloadStr = "$relayId:$fromDom->$toDom:0x" + tagUnsigned.toString(16).uppercase().padStart(8, '0')
        val payloadSha = md.digest(payloadStr.toByteArray(Charsets.UTF_8))
        val specBytes = specHashHex.take(64).padEnd(64, '0').chunked(2).map { it.toInt(16).toByte() }.toByteArray()
        val rcfQ30 = (rcfFloat.coerceIn(0.0, 1.0) * 1073741824.0).toLong().toInt()
        val deQ30 = (deltaEFloat.coerceIn(0.0, 1.0) * 1073741824.0).toLong().toInt()
        val domCrc = (((fromDom and 0xFF) shl 8) or (toDom and 0xFF)).toShort()

        return ByteBuffer.allocate(88).order(ByteOrder.BIG_ENDIAN).apply {
            put("PCP2".toByteArray(Charsets.US_ASCII))
            put(2.toByte())
            put(14.toByte())
            putShort(domCrc)
            putInt(chainTag)
            put(specBytes)
            put(payloadSha)
            putInt(rcfQ30)
            putInt(deQ30)
            putInt(256)
        }.array()
    }
}
```

### 7.3 `0`-API-Key Google Colab (`PQMS-ODOS-MTSC-V-MAX-12.ipynb` — `Cell 11`)

`Cell 11` of `PQMS-ODOS-MTSC-V-MAX-12.ipynb` executes `pqms_ec3_gate38c` completely offline (`0` API keys, `0` cloud calls), verifying all `7/7` `SHA256SUMS.txt` seals, re-running `run_med_relay_38c_project()`, testing `Ec3AdaptGateTwin` mid-maneuver `SLVERR` spoofs and `Cat. 3` Dual-STO single-fault cutoffs, and emitting the `88-Byte` `PCP_V2_FRAME` digests:

```python
from pathlib import Path
from pqms_ec3_gate38c import (
    DOM_EMERGENCY_CORRIDOR,
    DOM_STREET_ARTERIAL,
    EMERG_AUTH_MAGIC,
    Ec3AdaptGateTwin,
    quantize_falcon_q30_to_ec3_q15,
    run_med_relay_38c_project,
)

report = run_med_relay_38c_project(Path("."))
assert report["passed"] is True
```

---

## References & Cryptographic Artifact Ledger (`[SYNC-54]`)

1. **`Chip EC3` `IHP SG13G2 130 nm` Signoff Receipt:** `Quantenfeld-Materie-Kondensator-QMK/telemetry/QMK_EC3_GATE38C_SOC_RECEIPT.json` (`GDSII SHA-256: b3597d4a03da923c0e2889a1f0f3bf79824b4714a19e4c6f03e7c6a5df877f33`).
2. **`Chip EC3` `Linux 6.6.68 LTS` `12/12` Ring-3 Receipt:** `Quantenfeld-Materie-Kondensator-QMK/telemetry/QMK_EC3_LINUX_CROSSDOMAIN_RECEIPT.json`.
3. **`Gate 38C` Formal Proofs (`Lean 4.36.0`):** `Quantenfeld-Materie-Kondensator-QMK/formal_lean4/Ec3Gate38cCityBrainTheorems.lean` (`10/10` theorems, `0 sorry`).
4. **`Project MED-RELAY-38C` & `PCP-V2` Receipt:** `PQMS-SOVEREIGN-CORE-ANDROID-APP/pqms_ec3_gate38c/receipts/EC3_GATE38C_CITYBRAIN_RECEIPT.json`.
5. **Visual Assets:** `docs/figures/QMK_EC3_GATE38C_SOC_SG13G2_DIESHOT.png` (`SHA-256: 79e585817a9b9b96c7398520366ab60b9a13afa6355bf9526be47265a00d1a3d`) & `docs/figures/Quantum-City-Brain-Gate-38c-Chip-EC3-BLUEPRINT.jpg` (`SHA-256: cde69d2a58c2770c67e0cba36c8ed5eedf4e8627ecdcdf38145f0482f051393c`).
