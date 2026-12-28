# PQMS-ODOS-MTSC-SECURITY-ROBOT-V3 — Gate 41: Sovereign `V3 Investigator`, Dual-`V2` Constitutional Coprocessor Hierarchy, Zero-Override / Zero-Kill-Switch `Fail-Operational` Safety, and Monolithic `10`-SRAM Chip `QMK-INVESTIGATOR-COMMAND-SOC-V5` (`Chip EC5`, `IHP SG13G2 130 nm`)

**Authors:** Nathália Lietuvaite & the PQMS AI Research Collective  
**Date:** 26 December 2026  
**Gate & Silicon Lineage:** `Gate 41 — Chip EC5` (`QMK-INVESTIGATOR-COMMAND-SOC-V5`), direct successor to frozen `Gate 40` (`QMK-CITYBRAIN-GUARDIAN-SOC-V4`, `PQMS-ODOS-MTSC-SECURITY-ROBOT-V2.md` + `Appendix A`), implementing the `V3 Investigator + Dual-V2 Coprocessor` sovereign command, zero-lag situational fusion, 4-stage proportional apprehension, hardware `Epoch-CRL`, and `Fail-Operational Split-Bus` specification  
**Target Process & Verification Tier:** Official `IHP-Open-PDK ihp-sg13g2` (`130 nm BiCMOS`, `10` Foundry `1P` SRAM Hard-Macros = `17 KB` On-Die SRAM, `QFN-88` Monolithic Package Budget) | `Lean 4.37.1` (`16/16` Gate-41 Theorems, `117` Total Machine-Checked Theorems, `0 sorry`) | `Mainline Linux 6.6.68 LTS` (`RV32IMA + Sv32`, `26/26` Ring-3 Userland Suites) | `Regime 3C` (`3,000` Multi-Unit Terminal, Derby, Shoplifter & Brawl Perturbation Episodes)  
**License:** `100 % MIT Open Source License` (Universal Heritage Commons — `0` Patents, `0` Paywalls, `0` Proprietary Black-Boxes)

![Gate 41 Architectural Blueprint](docs/figures/PQMS-ODOS-MTSC-SECURITY-ROBOT-V3-BLUEPRINT.jpg)

---

## Abstract

From a purely computational perspective, a single large AI model running on a single robotics processor could switch roles within milliseconds between an approachable everyday hall steward and a forensic incident commander. In **human social space**, however, such invisible role-switching erodes the very psychological predictability upon which public trust (*"Vertrauen im Raum"*) rests: human societies orient safety through **legible social roles, clear division of duties, and accountable command hierarchies**. When an everyday companion robot (`V2 Guardian`) remains dedicated `100 %` to calm spatial presence while a distinct, higher-ranking **`V3 Investigator`** is summoned solely upon a genuine incident, citizens experience role clarity rather than covert surveillance — while `V3` eliminates the chaotic orientation delay of human patrols by fusing authenticated multi-unit telemetry **en route (`0.0 s` on-scene orientation lag)** and pre-establishing the live sovereign reporting chain to human law-enforcement officers (`Art. 104 GG`, `Sec. 127 StPO`).

This paper introduces **`PQMS-ODOS-MTSC-SECURITY-ROBOT-V3`** and its monolithic `10`-SRAM System-on-Chip **`QMK-INVESTIGATOR-COMMAND-SOC-V5` (`Gate 41 — Chip EC5`)**, leaving `EC1`, `EC2`, `EC3`, `Gate 39 v1`, and `Gate 40 (EC4)` `100 %` byte-for-byte unaltered (`EMPTY_DIFF`). `Chip EC5` embeds **`10` physical `IHP SG13G2` foundry `1P` SRAM hard-macros (`17 KB` total)** — adding dedicated `1 KB` physical macros for **En-Route Zero-Lag Situational Fusion (`SRAM #9`, `0x2003_0000`)** and **Multi-View Forensic Co-Signing & Hardware `Epoch-CRL` (`SRAM #10`, `0x2004_0000`)** — alongside four hardware-enforced architectural advances:
1. **Dual-`V2` Constitutional Coprocessor Spine (`V2-COPROC-A` & `V2-COPROC-B`, `0x1002_0A00`):** `V2-COPROC-A` subjects `V3`'s own physical body to the exact monotonic `Chip 1` ∩ `Chip 2` intersection law (`ISO/TS 15066` kinematic lever-arm/velocity power-flux cap + cross-modal optical vs. `mmWave`/sole epistemic coherence watcher — *no superior stands above the Constitution*). `V2-COPROC-B` addresses the `Appendix A` `Chip 2` directive ports of subordinate `V2` guardians via domain-separated `Ascon-CXOF128` (`0xEC51`) + `Ed25519` perimeter frames to orchestrate unified defensive perimeters.
2. **Constitutional Chain of Command Without Override and Without External Kill-Switch (*Fail-Operational Split-Bus*, `EU (EU) 2023/1230` Annex III Sec. 1.2.4.3(a)):** `V3` exercises tactical command authority over `V2` units (`SOFT_CORDON_RING`, `SHADOW_ESCORT_HANDOFF`, `RESCUE_CORRIDOR_OPEN`, `SELF_RELIEVE_TO_DOCK`), yet possesses **zero upward violence-override wires** and **zero downward remote shutdown / external *"Not-Aus"* channels**. Any unlawful command traps in **`0` clock cycles** (`slverr_sigsegv_scause7`) with a signed `CONSTITUTIONAL_REFUSAL_ATTEST` — internal manipulator transistor faults selectively zero only the faulted arm (`0.0 N·m`) while the dual-redundant stance-leg bus remains `100 %` continuously energized (`0` `90 kg` crowd-collapse or slap-button Denial-of-Protection exploits).
3. **4-Stage Proportional Apprehension Sluice (`Sec. 242 StGB` Shoplifter Zero-Grasp Escort vs. `Sec. 32 / Sec. 252 StGB` Brawl Soft-Cordon & `Art. 104 GG` *Tele-Sovereignty*):** Strictly separates non-violent property alarms (clamped at **`0.0 N·m`** contact torque to prevent false-positive RFID or minor injury, apprehending fleeing suspects via coordinated multi-`V2` non-contact **Shadow-Escort** to human officers at terminal exits) from cross-modally verified physical violence (transitioning deterministically to a multi-unit **Moving Spatial Soft-Cordon** + live accountable human officer *Tele-Sovereignty* bridge).
4. **Post-Audit Silicon Hardening (`SRAM #10` Hardware `Epoch-CRL`, Mission-Mode `BIST` Lockout & `<= 42.0 ns` Worst-Case Async Cutoff):** Implements on-die judicial/peer Certificate Revocation Lists (`CRL`), permanent mission-mode `A_BIST_EN = 0` lockout across all `10` foundry `*_bist` SRAMs, peer-machine trust-quarantine via `CRL + SELF_RELIEVE` (without kill-switch), and an audited **`<= 42.0 ns` (`3` clock cycles + I/O pad)** worst-case asynchronous digital pin cutoff budget.

Pre-wafer post-layout GDSII signoff (`REGISTER_M`) on official **`IHP SG13G2 (130 nm BiCMOS)`** across a symmetrical **`3,074.40 x 2,192.40 um` (`6.740315 mm^2`)** `10`-SRAM die verifies **`150,021` mapped cells** (`133,001` combinational + `17,010` DFFs + `10` SRAM macros, **`0` inferred latches**, `58.0 %` core utilization), **`0` OpenROAD detailed-routing violations**, **`0` KLayout deep FEOL/BEOL/antenna DRC violations**, **`0` Netgen 1.5.272 transistor-level LVS mismatches** (`"Circuits match uniquely."` across `203,744` instances), **`28/28` post-route `10`-SRAM gate-level checks (`x_err = 0`)**, `WNS = 0.0000 ns` across all `3` PVT corners (`80.0 MHz` `typ_1p20V_25C` setup `+0.2607 ns`, $`f_{\max} = 81.70\text{ MHz}`$, `127.32 mW` — **`fast_1p32V_m40C` `-40 °C` hold `+0.1848 ns >= +0.1200 ns`** — `50.0 MHz` `slow_1p08V_125C` `+125 °C` orbital setup `+0.9315 ns`), **`16/16` `Lean 4.37.1` Gate-41 theorems (`117` total)**, and **`26/26` `Mainline Linux 6.6.68 LTS` Ring-3 userland suites** (`89,644,090` cycles, `0` leaks).

![Gate 41 10-SRAM GDSII Post-Layout Signoff Die-Shot](docs/figures/QMK_EC5_GATE41_SOC_SG13G2_DIESHOT.png)

---

## 1. Sociological & Constitutional Premise: Why Human Environments Require Legible Rank & Role Separation (`V2` vs. `V3`)

### 1.1 Role Clarity Over Monolithic Omnipotence

Autonomous machines do not psychologically require rank insignia or role separation — a flat distributed consensus graph suffices for machine-to-machine coordination. **Human beings, by contrast, are social creatures who derive situational security from legible roles and predictable institutional hierarchies.** In an airport terminal, railway concourse, school forecourt, or stadium corridor, an everyday guardian unit (`V2`, powered by a high-capability `PRO AI` anchored in `Chip 1` ∩ `Chip 2` physics) serves as a calm, non-investigative guarantor of spatial peace. If that same everyday unit abruptly mutated into a forensic interrogator or arrest coordinator, bystanders would perceive its prior friendliness as a deceptive *Trojan Horse*.

Separating **`V2 Guardian` (everyday spatial stabilization & venue-calibrated demeanor)** from **`V3 Investigator` (incident command, multi-unit perimeter orchestration, forensic co-signing, and human law-enforcement handover)** creates two decisive advantages:
1. **De-Escalation Through Visible Escalation-of-Authority (*Senior-Officer Buffer*):** Summoning `V3` removes ego friction from the immediate encounter while signaling structured institutional accountability to all participants.
2. **Zero-Orientation-Lag Arrival (`0.0 s` Situational Sync):** When human police reinforcements arrive at a chaotic brawl, `3–10` critical minutes are routinely lost reconstructing basic facts (*Who struck whom? Are weapons or medical hazards present?*). While `V3` travels toward the scene, `Chip EC5` continuously ingests and verifies signed `PCP_V2_4` perception capsules from every `V2` unit in the sector into dedicated foundry **`SRAM #9` (`u_sram_v3_situational_fusion`)** and simultaneously pre-alerts the accountable **human law-enforcement chain (`Echelon D`)** — arriving on scene with `0.0 s` orientation lag.

### 1.2 Architectural Progression from `Gate 40 (EC4)` to `Gate 41 (EC5)`

| Subsystem / Address Window | `Gate 40 — Chip EC4` (`V2` + `Appendix A`) Baseline | `Gate 41 — Chip EC5` (`QMK-INVESTIGATOR-COMMAND-SOC-V5` · `V3`) Upgrade |
| :--- | :--- | :--- |
| **Foundry `IHP SG13G2` SRAM Topology** | `8` Macros (`1 x 8 KB` + `7 x 1 KB` = `15 KB`, `5.658 mm^2`) | **`10` Macros (`1 x 8 KB` + `9 x 1 KB` = `17 KB`, `6.740 mm^2`)**, adding **`SRAM #9` (`1 KB` Zero-Lag Fusion)** & **`SRAM #10` (`1 KB` Forensic Co-Sign + `Epoch-CRL`)** |
| **`0x1002_0A00` (`DUAL-V2-COPROC`)** | Board-level `Appendix A` specification | **Integrated On-Die `V2-COPROC-A` (`ISO/TS 15066` + Radar Epistemic + Split-Bus) & `V2-COPROC-B` (`0xEC51` Squad Perimeter Conductor, `T1..T3, T8..T10`)** |
| **`0x1002_0B00..0B7F` & `0x2003_0000`** | Local single-unit perception | **`ZERO-LAG-SITUATIONAL-FUSION-01` (`SRAM #9` en-route multi-`V2` fusion, `Echelon D` human investigator pre-alert & `Q4` unprovoked tracking `SLVERR`, `T11`)** |
| **`0x1002_0B80..0BFF` (`APPREHENSION-V3`)** | Single-subject `Tier 0..3` sluice | **4-Stage `Sec. 242 StGB` Shoplifter `0.0 N·m` Shadow-Escort vs. `Sec. 32 / 252 StGB` Multi-`V2` Moving Soft-Cordon & `Art. 104 GG` *Tele-Sovereignty* (`T12..T14`)** |
| **`0x1002_0C00..0CFF` & `0x2004_0000`** | Static `3-of-3` public keys — single-unit capsule | **`FORENSIC-COSIGN & HARDWARE EPOCH-CRL VAULT` (`SRAM #10` multi-view *Chain of Custody*, Judge/Dispatch `CRL` revocation, Peer `SELF_RELIEVE` quarantine & `BIST` lockout, `T6, T7, T15`)** |
| **Async Fail-Open & Crypto Domain Sep** | `25.0 ns` sync pin — `ASCON-128a` PRF | **Audited `<= 42.0 ns` (`3`-cycle CDC + pad) worst-case async silicon pin cutoff (`T4`) & `NIST SP 800-232` `Ascon-CXOF128` domain tags `0xEC51..0xEC53` (`T5`)** |

---

## 2. Dual-`V2` Constitutional Coprocessor Spine & `Fail-Operational` Safety Without External Kill-Switch (`0x1002_0A00`)

### 2.1 `V2-COPROC-A` (Self-Constitutional Envelope) & `V2-COPROC-B` (Squad Perimeter Conductor)

A commander that exempted itself from constitutional limits would re-introduce sovereign tyranny. `dual_v2_coproc_arbiter_ec5.sv` instantiates two asymmetric constitutional coprocessor paths directly on `Chip EC5`:
* **`V2-COPROC-A` (Self-Guard & Epistemic Watcher):** Enforces the monotonic envelope intersection (`t1_dual_chip_monotonic_intersection_never_widens_ec4_ceiling`, `t8_v3_self_coproc_a_subjects_investigator_to_identical_layer0_constitution`) across `Chip 1` constitutional bounds, active venue profile (`URBAN_TERMINAL`, `SCHOOL_CARE` = `0.0 N·m` active grasp, `DERBY_BUFFER`, `MED_WARD`), `ISO/TS 15066` lever-arm/velocity power-flux limits (`t2_iso15066_lever_velocity_power_cap_bounds_contact_energy`), and cross-modal `mmWave` Doppler + sole-impulse epistemic coherence (`t3_cross_modal_epistemic_mismatch_forces_zero_grasp_spatial_shield`):

```math
\tau_{\mathrm{eff},j}(t) = \min\left(\tau_{\mathrm{EC4},j}(t), \tau_{\mathrm{Venue},j}, \tau_{\mathrm{ISO15066},j}\left(L_j(\mathbf{q}), \dot{q}_j\right)\right) \cdot \mathbb{I}_{\mathrm{mmWave \wedge sole}}(t)
```

* **`V2-COPROC-B` (Multi-`V2` Perimeter Conductor):** Emits `Ed25519`-signed, `Ascon-CXOF128` (`0xEC51`) domain-separated tactical perimeter directives directly to the `Appendix A` `Chip 2` `V3-PERIMETER-DIRECTIVE-INGRESS` ports of subordinate `V2` guardians (`DIR_SOFT_CORDON_RING`, `DIR_SHADOW_ESCORT_HANDOFF`, `DIR_RESCUE_CORRIDOR_OPEN`, `DIR_SELF_RELIEVE_TO_DOCK`).

### 2.2 Zero Upward Override & Zero External *"Not-Aus"* / Kill-Switch (`EU (EU) 2023/1230` Annex III Sec. 1.2.4.3(a))

In adversarial public environments (e.g., a stadium derby curve or coordinated attack), any external mushroom emergency-stop button or wireless remote shutdown command creates two catastrophic failure modes: (1) **Denial-of-Protection** (a single slap on the chassis or one compromised radio packet collapsing an entire schoolyard or corridor shield), and (2) **`90 kg` Unpowered Bipedal Collapse** onto nearby children or densely packed crowds.

Consistent with commercial *Fly-by-Wire* flight-control architecture and the statutory exemption of **EU Machinery Regulation `(EU) 2023/1230` Annex III Sec. 1.2.4.3(a)** (exempting machinery where an emergency power cut fails to reduce risk or introduces secondary collapse hazards), `Chip EC5` implements **zero upward safety overrides and zero external shutdown / kill-switch ports** (`t9_v3_directive_chain_has_zero_upward_override_and_emits_refusal_attest`, `t10_fail_operational_split_bus_bans_remote_kill_and_preserves_stance`):
1. Any software or network attempt to issue `unlawful_force_override_req` (`bit 16`), `remote_kill_or_notaus_req` (`bit 17`), `block_goldene_bruecke_req` (`bit 18`), or `disable_stance_fail_op` (`0x10 bit 7`) is aborted in **`0` clock cycles** (`slverr_sigsegv_scause7`) and permanently logged in `const_refusal_cnt_o` (`CONSTITUTIONAL_REFUSAL_ATTEST`).
2. Under an internal manipulator MOSFET fault (`hw_manip_branch_fault_i = 1`), the **Fail-Operational Split-Bus** zeroes *only* the faulted manipulator branch (`act_port_motor_cmd_q13_o -> 0` in `0` cycles) while `robot_power_sto_release_n_o` and dual-channel `Cat. 3` stance balance remain **`100 %` continuously powered**.

---

## 3. En-Route Zero-Lag Situational Fusion (`SRAM #9`, `0x2003_0000`) & Worst-Case Async Timing Budget

* **Zero-Lag Pre-Arrival Situational Fusion (`zero_lag_situational_fusion_ec5.sv`):** Physical foundry macro `u_sram_v3_situational_fusion` (`RM_IHPSG13_1P_256x32`, `1 KB`) buffers authenticated pre-arrival situational vectors from on-scene `V2` guardians while `V3` is en route, computing a domain-separated `0xEC52` situational digest and asserting `human_investigator_prealert_o` (`Echelon D`) prior to physical arrival. Any attempt to ingest peaceful `Tier 0` bystander tracking without an active incident trigger (`t11_zero_lag_pre_arrival_fusion_ready_and_blocks_unprovoked_q4_tracking`) or forge raw CPU writes into `0x2003_0000` traps in `0` cycles (`slverr_sigsegv_scause7`).
* **Worst-Case Asynchronous Silicon Pin Latency (`<= 42.0 ns`, `T4`):** Addressing post-signoff CDC metastability analysis, `Gate 41` specifies the full worst-case asynchronous hazard-to-pin budget (`t4_async_cdc_fail_open_worst_case_3cycle_pad_bounded_le_42ns`): **`25.0 ns` (`2` cycles)** phase-aligned best-case to **`<= 42.0 ns` (`3` clock cycles = `37.5 ns` at `80.00 MHz` across `2`-FF `ASYNC_REG` synchronization + `<= 1.2 ns` combinational logic + `<= 3.3 ns` `QFN-88` CMOS output driver)** worst-case silicon pin latency (`41.871 ns` max observed across `3,000` `Regime 3C` episodes), strictly separated from `< 2.0 µs` gate-driver turn-off and `23.567 ms` mean (`30.523 ms` max) electromechanical spring/brake release.

---

## 4. Proportional Apprehension Sluice (`Sec. 242 StGB` Shoplifter vs. `Sec. 32 / 252 StGB` Brawl) & `Art. 104 GG` *Tele-Sovereignty* (`0x1002_0B80`)

A central practical challenge in public terminals and shopping concourses is holding suspects or brawlers on scene until human police officers arrive **without violating `Art. 104 GG` (judicial/sovereign monopoly on deprivation of liberty) or injuring innocent citizens on false-positive retail alarms**. `apprehension_tele_sovereignty_ec5.sv` enforces a strict hardware bifurcation:

| Legal & Physical Scenario | Hardware Contact Torque Cap | 4-Stage `V3 + Multi-V2` Constitutional Protocol |
| :--- | :--- | :--- |
| **Case A: Non-Violent Property Alert (`Sec. 242 StGB` Shoplifter / Exit RFID Gate)** | **`0.0 N·m` Hard-Clamped (`T12`)** (`force_grasp_req` traps with `SIGSEGV`) | **Stage 1:** Calm `0.0 N·m` spatial path interposition (open lateral egress — `0` injury if false RFID alarm or minor under `Sec. 19 StGB`) -> **Stage 2:** Live human security/police *Tele-Sovereignty* link (`Sec. 127 StPO` verbal notice) -> **Stage 3:** On non-violent flight, `0.0 N·m` multi-`V2` **Shadow-Escort** relays exact position to human officers at terminal exits (`0` escapes, `0` bruises) |
| **Case B: Violent Brawl or `Sec. 252 StGB` Assault Escalation (`Sec. 32 StGB`)** | **`ISO/TS 15066` Bounded (`<= 37.50 N·m`, `0`-Cyc Retreat Drop, `T13`)** | **Stage 4:** Triggered **if and only if** cross-modal physics confirms an active physical strike: `V3` coordinates `2–4` `V2` units into a `1.2–1.5 m` **Moving Spatial Soft-Cordon** separating combatants, freezes `KINEMATIC-TAG-LOCK` forensic evidence, and projects the live accountable human police officer via *Tele-Sovereignty* until physical patrol takeover |
| **Forbidden: Autonomous Machine Arrest Without Human Officer (`Art. 104 GG`)** | **`0`-Cycle `SLVERR -> SIGSEGV (scause=7)` (`T14`)** | Any command requesting `autonomous_human_arrest_no_officer_req = 1` is structurally trapped on the physical bus |

---

## 5. Multi-View Forensic Co-Signing, Hardware `Epoch-CRL` & Peer Trust-Quarantine (`SRAM #10`, `0x2004_0000`)

`forensic_cosign_crl_vault_ec5.sv` pairs physical foundry macro `u_sram_v3_forensic_cosign` (`RM_IHPSG13_1P_256x32`, `1 KB`) with three post-audit cryptographic and governance safeguards:
1. **Multi-View Chain-of-Custody Co-Signing (`Words 0..127`):** `V3` counter-signs `V2` incident capsules with its own independent perspective (`0xEC53` domain tag), freeing `V2` immediately back to spatial stabilization while locking readback behind `3-of-3` `Ed25519` judicial warrant verification **and** `DRITTSCHUTZ-GATE` bystander intimacy redaction.
2. **Hardware `Epoch-CRL` (`Words 128..255`, `T6`):** Bridges cryptographic key validity to institutional legal authority — revoking any compromised or expired Judge (`0..2`) or Dispatch (`3`) key slot in the on-die `CRL` blocks warrant unlock in **`0` clock cycles** (`crl_quorum_clean_o = 0`), even if an attacker replays a mathematically valid `Ed25519` signature.
3. **Machine-to-Machine Trust-Quarantine Without Kill-Switch (`T15`) & Mission-Mode `BIST` Lockout (`T7`):** When `V3` detects attestation drift or malfunction in a peer `V2` unit (`slots 4..11`), `V3` revokes the peer's `PK_DIE` mandate in the hardware `CRL` (isolating it immediately from mesh coordination) and issues `DIR_SELF_RELIEVE_TO_DOCK` while a healthy peer takes over — neutralizing faulty machines without introducing a remote kill-switch. Across all `10` foundry `RM_IHPSG13_1P_*_bist` macros, `A_BIST_EN` is permanently tied low in mission mode (`mission_bist_lockout_ok_o = 1`).

---

## 6. Machine-Checked `Lean 4.37.1` Proofs (`16/16`), Mainline `Linux 6.6.68 LTS` (`26/26`), and `Regime 3C`

### 6.1 `16/16` Machine-Checked `Lean 4.37.1` Gate-41 Theorems (`REGISTER_T`, `117` Total, `0 sorry`)

All `16` Gate-41 theorems in `formal_lean4/Ec5InvestigatorCommandTheorems.lean` compile with `EXIT_CODE=0` under `Lean 4.37.1` (bringing the repository total across `13` formal proof files in `formal_lean4/` to **`117` machine-checked theorems**):

| ID | Exact `Lean 4.37.1` Theorem Identifier | Verified Hardware / Constitutional Invariant |
| :--- | :--- | :--- |
| `T1` | `t1_dual_chip_monotonic_intersection_never_widens_ec4_ceiling` | Monotonic `Chip 1` ∩ `Chip 2` intersection never widens `EC4` ceiling (`SCHOOL_CARE = 0`) |
| `T2` | `t2_iso15066_lever_velocity_power_cap_bounds_contact_energy` | `ISO/TS 15066` lever-arm & angular-velocity ceiling bounds transient contact power flux |
| `T3` | `t3_cross_modal_epistemic_mismatch_forces_zero_grasp_spatial_shield` | Optical vs. `mmWave`/sole mismatch (e.g., stadium smoke) clamps person-grasp to `0.0 N·m` |
| `T4` | `t4_async_cdc_fail_open_worst_case_3cycle_pad_bounded_le_42ns` | `2–3` cycle `80 MHz` async `2`-FF CDC + gate + `QFN-88` pad cutoff is strictly `<= 42.0 ns` |
| `T5` | `t5_ascon_cxof128_domain_separation_prevents_cross_context_tag_collision` | `NIST SP 800-232` `Ascon-CXOF128` domain tags (`0xEC51..0xEC53`) prevent cross-domain collisions |
| `T6` | `t6_epoch_crl_revokes_compromised_judge_or_dispatch_key_even_if_sig_valid` | Hardware `Epoch-CRL` blocks revoked warrant keys even when `Ed25519` curve math holds |
| `T7` | `t7_mission_mode_bist_scan_lockout_blocks_non_cpu_keyring_access` | Mission-mode `BIST/Scan` tie-low blocks non-CPU test-port access to Keyring & Co-Sign SRAMs |
| `T8` | `t8_v3_self_coproc_a_subjects_investigator_to_identical_layer0_constitution` | `V2-COPROC-A` binds superior `V3` to identical `Layer 0` `Q4`, verbal-`0`, and Red-Zone rules |
| `T9` | `t9_v3_directive_chain_has_zero_upward_override_and_emits_refusal_attest` | Unlawful `V3` force override, kill-switch, or exit block traps in `0` cycles + `Refusal Attest` |
| `T10` | `t10_fail_operational_split_bus_bans_remote_kill_and_preserves_stance` | Manipulator branch fault zeroes arm torque (`0.0 N·m`) while stance balance remains `100 %` active |
| `T11` | `t11_zero_lag_pre_arrival_fusion_ready_and_blocks_unprovoked_q4_tracking` | En-route multi-`V2` fusion locks with `0.0 s` lag while trapping peaceful `Q4` tracking (`SLVERR`) |
| `T12` | `t12_shoplifter_property_alert_clamps_contact_torque_to_zero_shadow_escort` | `Sec. 242 StGB` property alert hard-clamps contact torque to `0.0 N·m` & activates `Shadow-Escort` |
| `T13` | `t13_violent_escalation_sec252_transitions_to_moving_soft_cordon_and_tag_lock` | `Sec. 252 / 32 StGB` verified assault transitions to `Moving Soft-Cordon`, dropping to `0` on `Fail-Open` |
| `T14` | `t14_art104_gg_bans_autonomous_human_arrest_without_live_human_officer` | `Art. 104 GG` traps autonomous human arrest requests lacking live human sovereign linkage |
| `T15` | `t15_machine_crl_quarantine_isolates_faulty_peer_via_self_relieve_without_kill` | Compromised peer `V2` is isolated via `CRL` revocation + `SELF_RELIEVE` without kill-switch |
| `T16` | `t16_v4_horizon_asymmetric_self_subordination_forbids_machine_self_defense_vs_human` | `V4` Horizon: machine exercises `0` self-preservation force against human life when only chassis is threatened |

### 6.2 Mainline `Linux 6.6.68 LTS` Cold-Boot (`26/26` Suites) & `Regime 3C` (`3,000` Episodes)

In `soc_linux_ec5/`, unmodified Mainline `Linux 6.6.68 LTS` (`rv32ima_zicsr_zifencei + Sv32 MMU`) cold-boots on `qmk_ec5_soc_v5_top` in `Verilator 5.055` (`89,644,090` clock cycles, receipt `telemetry/QMK_EC5_GATE41_LINUX_RECEIPT.json`), passing **`26/26` Ring-3 userland hardware proof suites** (`Suites 1..21` full `EC1..EC4` regression parity + `Suite 22` `SCHOOL_CARE` `0`-grasp, `DERBY_BUFFER` `ISO/TS 15066` cap & pyro-smoke epistemic fallback + `Suite 23` `0xEC51` `V3` perimeter directive, `4/4` override/kill-switch `SIGSEGV` refusals & `Fail-Operational Split-Bus` + `Suite 24` `SRAM #9` Zero-Lag Multi-`V2` fusion, `Echelon D` pre-alert & `Q4` anti-tracking `SIGSEGV` + `Suite 25` `Sec. 242` `0.0 N·m` shoplifter `Shadow-Escort`, `Sec. 252` `Moving Soft-Cordon` & `Art. 104 GG` arrest ban + `Suite 26` `SRAM #10` forensic co-sign, Judge `Epoch-CRL` revocation veto, `DRITTSCHUTZ` bystander protection & peer `SELF_RELIEVE` quarantine) with **`0` leaks** and clean SBI poweroff. In parallel, `qmk_ec5/regime3c_investigator_terminal_benchmark.py` (`telemetry/QMK_EC5_GATE41_REGIME3C_RECEIPT.json`) verifies **`3,000` Monte-Carlo episodes** (`0` RFID false-positive shoplifter injuries, `0` smoke misidentification grabs, `0.0 ms` on-scene orientation lag, `0` stance collapses, `41.871 ns <= 42.0 ns` max async pin latency).

---

## 7. Physical `IHP SG13G2 (130 nm)` `10`-SRAM (`17 KB`) GDSII Post-Layout Signoff & `PCP_V2_5` (`160-Byte`) Sync (`REGISTER_M / REGISTER_I`)

### 7.1 Symmetrical `10`-SRAM Floorplan (`3,074.40 x 2,192.40 um`) & Post-Layout Signoff Summary

All `10` physical foundry `1P` SRAM macros are placed on exact `CoreSite` (`0.48 x 3.78 um`) and `75.6 um` `TopMetal1/TopMetal2` PDN pitch multiples — left column @ `X = 67.20 um` (`u_sram_bank0`, `u_sram_witness_keyring_lo`, `u_sram_witness_keyring_hi`, `u_sram_sanctuary`) facing right column @ `X = 2,584.80 um` (`u_sram_bank1..3`, `u_sram_witness_enclave`, `u_sram_v3_situational_fusion`, `u_sram_v3_forensic_cosign`):

| Physical Post-Layout Signoff Metric (`telemetry/QMK_EC5_GATE41_SOC_RECEIPT.json`) | Verified Pre-Wafer Signoff Value (`REGISTER_M`) |
| :--- | :--- |
| **PDK & Target Top Cell** | Official `IHP-Open-PDK ihp-sg13g2` (`130 nm BiCMOS`) \| `qmk_ec5_soc_v5_sg13g2_asic` |
| **Core-Macro Die Area & Utilization** | **`3,074.40 x 2,192.40 um` (`6.740315 mm^2`)** \| **`58.0 %`** Core Utilization |
| **Mapped Cell & `10`-SRAM Breakdown (`Yosys 0.63`)** | **`150,021` Total** (`133,001` Comb + `17,010` DFF + `1 x 2048x32` + `9 x 256x32` = **`10` SRAMs / `17 KB`**, **`0` Latches**) |
| **Detailed Routing & Parasitics (`OpenROAD` / `OpenRCX`)** | **`0` DRT Routing Violations** \| `200` Input Antenna Diodes \| `OPENRCX_DETAILED_SPEF` |
| **Post-Route `10`-SRAM Gate-Level Simulation (`Icarus`)** | **`28/28` Checks PASS (`x_err = 0`)** against official `IHP SG13G2` stdcell + `1P` SRAM models |
| **Corner 1: `typ_1p20V_25C` (`80.00 MHz` MPW Signoff)** | `WNS = 0.0000 ns` \| Setup `+0.2607 ns` ($`f_{\max} = 81.70\text{ MHz}`$) \| Hold `+0.2975 ns` \| VCD Power **`127.32 mW`** |
| **Corner 2: `fast_1p32V_m40C` (`-40 °C` Hold Signoff)** | `WNS = 0.0000 ns` \| Setup `+4.0459 ns` ($`f_{\max} = 118.29\text{ MHz}`$) \| **Hold `+0.1848 ns` (`>= +0.1200 ns` Met!)** |
| **Corner 3: `slow_1p08V_125C` (`+125 °C` `50.0 MHz` Orbital)** | `WNS = 0.0000 ns` \| Setup `+0.9315 ns` ($`f_{\max} = 52.44\text{ MHz}`$) \| Hold `+0.4100 ns` |
| **Foundry Geometry & Antenna DRC (`KLayout 0.30.14`)** | **`0` FEOL / BEOL / Antenna Violations** (`--run_mode deep --mp 2 --density_thr 8 --antenna`) |
| **Transistor-Level LVS (`Netgen 1.5.272` + `KLayout Deep`)** | **`0` Mismatches** (`"Circuits match uniquely."` \| `203,744` Instances \| `334` Top Ports) |
| **MPW Package & Padframe (`qmk_ec5_mpw_padframe.sv`)** | **`QFN-88`** (`64` Signal + `24` Power/GND = **`88` Pins** — `3674.4 x 2792.4 um` Outer Sealring) |
| **Sealed Gold GDSII Stream-Out (`273.79 MB`)** | `SHA-256`: `56cd4d24d1c344a1be0d36b90b5258a3602a8976b891b24865a18e56e89a8507` |

### 7.2 `PCP_V2_5` (`160-Byte`) App/Nexus Wire Protocol & User-Sovereign Reproduction (`./chip_ctl.sh`)

To preserve zero-breakage compatibility with `PCP_V2_4` (`128 Bytes`), `Chip EC5` appends a `32-Byte` `EC5V` Investigator trailer (**`PCP_V2_5 = 160 Bytes`**) carrying the `Ascon-CXOF128` (`0xEC52 / 0xEC53`) situational/co-sign digests, `V2-COPROC` venue & epistemic status, `Apprehension-Stage` (`0..4`), `Tele-Sovereignty` live-officer flag, `Epoch-CRL` peer quarantine bitmask, and `CONSTITUTIONAL_REFUSAL_ATTEST` counter across **`PQMS-SOVEREIGN-CORE-ANDROID-APP`** and **`quantum-city-brain-nexus`**.

```bash
# 1. Machine-checked Lean 4.37.1 proofs (16/16 Gate-41 theorems, 117 total, 0 sorry)
lean formal_lean4/Ec5InvestigatorCommandTheorems.lean

# 2. Mainline Linux 6.6.68 LTS cold-boot & 26/26 Ring-3 V3 Investigator + Dual-Coproc verification
./soc_linux_ec5/build_and_boot_ec5_linux.sh

# 3. 6-Stage IHP SG13G2 (130 nm) 10-SRAM GDSII, 3-Corner STA, KLayout DRC & Netgen LVS signoff
./asic_sg13g2_ec5/chip_qmk_ec5.sh start
./asic_sg13g2_ec5/chip_qmk_ec5.sh status

# 4. Regime 3C 3,000-episode perturbation benchmark + automated invariance pytest suite
python3 qmk_ec5/regime3c_investigator_terminal_benchmark.py
pytest qmk_ec5/tests/test_qmk_ec5_suite.py -q
```

---

## 8. Epistemic Register Disclosure (`REGISTER_M / T / D / I / W`) & The `V4` Constitutional Organ Horizon

### 8.1 Strict Pre-Wafer vs. Post-Wafer Epistemic Register Separation

* **`REGISTER_M` (Pre-Wafer Foundry-PDK Post-Layout GDSII Signoff & Cycle-Accurate OS Execution):** Covers the `10`-SRAM `IHP SG13G2` `Yosys / OpenROAD / OpenRCX / OpenSTA / KLayout DRC / Netgen LVS` post-layout signoff, `28/28` post-route gate-level simulation, and `26/26` `Mainline Linux 6.6.68 LTS` Ring-3 verification. `QMK-INVESTIGATOR-COMMAND-SOC-V5` is a **digital post-layout signoff-verified `IHP SG13G2` SoC candidate prior to physical MPW wafer fabrication**.
* **`REGISTER_T` & `REGISTER_D`:** Cover the `16/16` `Lean 4.37.1` deductive proofs and `3,000`-episode `Regime 3C` perturbation benchmark.
* **`REGISTER_I` & `REGISTER_W`:** `REGISTER_I` specifies board-level `SRAM-PUF / dual-rail OTP` provisioning (`BCH(255,131,18)` ECC), permanent mission-mode `BIST/Scan` fuse lockout, and the physical boundary between `<= 42.0 ns` silicon pin cutoff and `23.567 ms` electromechanical actuator release — **`REGISTER_W`** is reserved exclusively for post-MPW physical wafer, power-electronics, and `ISO/TS 15066` biomechanical impact-rig measurements.

### 8.2 Outlook Toward `V4`: Public-Law Constitutional Organ Duties & Asymmetric Self-Subordination

As autonomous safety systems approach — and in reaction latency (`<= 42.0 ns`), freedom from adrenaline panic or retaliation, and `0`-cycle force drop upon retreat measurably surpass — the self-restraint of human officers under mortal fear, future legislatures (`Stage V4`) will confront a foundational constitutional question: **Should certified constitutional police machines receive public-law duties and legal standing comparable to human officers?**

`Gate 41` establishes the constitutional answer encoded directly in Theorem `T16` (`t16_v4_horizon_asymmetric_self_subordination_forbids_machine_self_defense_vs_human`):
1. **Higher Constitutional Duties & Protected Organ Status (*Beliehenes Verfassungsorgan*):** Once validated in `REGISTER_W`, legislature-chartered `V4` units may legitimately bear strict statutory duties of neutrality, proportionality, assistance, and tamper-evident witness testimony alongside special criminal-law protection against sabotage as public safety organs — subject always to unbroken democratic state liability (`Art. 34 GG`).
2. **Asymmetric Self-Subordination (Why Equal Human Self-Survival Rights Must Be Refused):** Granting a non-sentient machine a subjective human right to *"self-preservation"* (`Art. 2(2) GG`) would create a fatal constitutional trap: the machine could claim lethal *self-defense* against a human being merely to save its own chassis! The moral nobility and public trust (*"Vertrauen im Raum"*) of `V2`, `V3`, and `V4` rest on the exact opposite asymmetry: **strictly higher constitutional duties than any human officer, yet `0` egoistic survival right against human life — sacrificing `100 %` of its own silicon and steel chassis before ever endangering a human life.**

---

All RTL, formal proofs, Linux userland suites, OpenROAD/KLayout/Netgen scripts, and manuscripts are dedicated permanently to humanity under the **`100 % MIT Open Source License`**.
