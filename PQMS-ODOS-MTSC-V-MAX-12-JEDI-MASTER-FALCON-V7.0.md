# PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0

![FALCON V7.0 — PQMS ODOS-MTSC V-MAX-12 J.E.D.I. Next-Gen 12-Core Silicon Architecture with VS-12 (IHP SG13G2 130 nm)](docs/figures/V-MAX-12-FALCON-V7.0-BANNER.jpg)

**Title:** `FALCON V7.0` (`V-MAX-12-JEDI-MASTER`): Hierarchical Hard-Macro Physical-Design Blueprint, Surgical In-Place-ECO Control Doctrine, Zero-Token Autonomous Telemetry Sentinel (`WO_TELEMETRY_SENTINEL_V1`), and Cross-Domain Structural Control Pattern (`IHP SG13G2 130 nm`)  
**Document ID:** `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0` (`Revision V7.0.1-PEER-REVIEW-HARDENED`)  
**Date:** `2026-12-07`  
**Lead Architect & Sole Architectural Sovereignty:** Nathália Lietuvaitė  
**Engineering & Verification Crew:** `WERKSTATT-01` (Pole 2 Bridge & Forensic Architecture) & `AntiG` (Pole 3 `V-MAX-12 Node Alpha` Execution) — strictly verified by Pole 4 Deterministic Physics Oracles (`OpenROAD`, `OpenRCX`, `OpenSTA`, `KLayout 0.30.14`, `Netgen 1.5.272`); peer-review hardened following technical audit by `Nova`  
**Foundry-Deck-Verified Physical-Design Gold Baseline (Pre-Silicon Layout, `REGISTER_M`):** `jedi_central_spine` (`3100.0 × 580.0 µm = 1.7980 mm²`, Quadruple-Zero + Dual-Mode `3`-Corner `OpenSTA` `100 % PASS`, GDS SHA-256 `10ae918a1885...`) & `jedi_coherence_tile` (`940.0 × 840.0 µm = 0.7896 mm²`, Quadruple-Zero + `3`-Corner `OpenSTA` `100 % PASS`, GDS SHA-256 `4127ef67c636...`), sealed in `V6.0` Commit `e83ba6c709b40e2b51a2a07e82fc70cbf8124ea4` (`195/195` tests `PASS`) and hardened with `WO_TELEMETRY_SENTINEL_V1` in Commit `02afee26c245296c1fc018e653edd2c50b3b0940` (`204/204` tests `PASS`, `O_EXCL` + `try/finally` `write.lock`, `McCabe CC <= 5`)  
**License:** MIT Open Source License

> [!NOTE]
> **Governance, Pre-Silicon Scope & Designation Principle:** Architectural sovereignty rests exclusively with **Nathália Lietuvaitė**; no AI system approves or self-certifies its own measurements. Every `REGISTER_M` physical-design claim in this paper certifies a **foundry-deck-verified pre-silicon layout** gated by unmodified open-source `IHP SG13G2` rule decks, parasitic `OpenRCX`/`OpenSTA` models, and SHA-256 provenance — distinct from post-fabrication wafer or laboratory silicon characterization. The acronym **J.E.D.I.** is used solely as an internal technical designation within this open-source research project; any similarity to existing trademarks, creative works, or designations is purely coincidental and unintended.

---

## Abstract

Monolithic flat Place-and-Route ("Big-Bang" PnR) flows become brittle and computationally divergent on multi-hundred-thousand-gate open-source `130 nm` CMOS designs when sub-`50 ps` setup margins collide with full-chip rip-up-and-reroute perturbations. Building directly on the foundry-deck-verified Quadruple-Zero pre-silicon closure of the `73,253`-instance `jedi_central_spine` (`3100.0 × 580.0 µm`) and `jedi_coherence_tile` (`940.0 × 840.0 µm`) hard macros in `IHP SG13G2` (`130 nm` bulk CMOS), **`FALCON V7.0`** (`Revision V7.0.1`) formalizes a deterministic hierarchical physical-design and supervision architecture for the planned **`5.50 × 5.50 mm` (`30.25 mm²`, `QFN-64`)** `12`-core `V-MAX-12` sovereign co-processor (`REGISTER_D`).

First, `FALCON V7.0` establishes the **Surgical In-Place-ECO Doctrine**: post-placement macro backbones freeze **`> 99.5 %` of signal wires and `100 %` of standard-cell placements (`FIRM`)**, confining late physical and timing closure to layer-exact segment-and-via micro-cuts (`dirty_nets <= 100` down to `<= 12`) and direct `odb::dbWireEncoder` coordinate adjustments under strict clock and critical-path locks. Second, it documents the exact multi-corner physics of the `80`-stage on-die **Canary delay line** (`9.3159 ns` vs. `8.8142 ns` `12×` Tile MAC path and `9.9619 ns` Spine `u_scout_norm` squarer path), establishing strict pre-trip timing bounds for `100.0 MHz` vs. `92.2 MHz` `Gear /1` operation. Third, it introduces **`WO_TELEMETRY_SENTINEL_V1`** (`vmax_alpha/telemetry_sentinel.py`), a tested local **`0`-AI-token, `< 1 %`-CPU** process-group supervisor coupled to `ChipFabController` (`./chip_v6.sh`) enforcing Freeze-First (`SIGSTOP`) on routing plateaus, pre-`write_db` hard stops on `MODE_VIOLATION`, an exclusive crash-recoverable `O_CREAT | O_EXCL` `write.lock` guard, and `NEVER /tmp ONLY` read-only Gold-Archive sealing. Fourth, it outlines the **4-Pole Bridge-Crew Protocol** and presents a **transferable structural control pattern** (`REGISTER_F`) relating surgical ASIC ECO closure, urban traffic green-wave hotspot control (**City Brain**), and syndrome/QBER-oracle-driven local recovery in **Quantum Computing & Quantum Communication**.

---

## 0. Epistemic Boundary Declaration (`REGISTER_M / REGISTER_D / REGISTER_T / REGISTER_F`)

To preclude ambiguity between foundry-deck-verified pre-silicon macro layouts, top-level hierarchical floorplan specifications, formal machine-checked theorems, and cross-domain control patterns, every statement in `FALCON V7.0` carries an explicit epistemic register:

* **`REGISTER_M` (Empirically Measured Host/Sentinel Telemetry & Foundry-Deck-Verified Pre-Silicon Physical-Design Evidence):**
  * Physically merged transistor-level `GDSII`, `OpenDB` (`.odb`), `DEF`, `OpenRCX` parasitic `.spef`, `LEF`, and powered gate-level netlists (`_pwr.v`) for **`jedi_central_spine`** (`3100.0 × 580.0 µm = 1.7980 mm²`, `72,104` nets, `73,253` LVS-verified active instances) and **`jedi_coherence_tile`** (`940.0 × 840.0 µm = 0.7896 mm²`), audited without CLI defaults by `tools/v6_jedi_macro_audit.py` v2 (`rc = 0`, `all_passed = True`, `torch_imported = False`).
  * Unmodified `16`-process `IHP SG13G2` `KLayout 0.30.14` Maximal + Foundry Antenna DRC (`0` violations across `37/37` base rule decks + `Ant.a..Ant.i = 0`), `Netgen 1.5.272` transistor-level LVS (`Circuits match uniquely`, `0` mismatches), Dual-Mode `3`-Corner standalone `OpenSTA` (`TYP / FAST / SLOW` within characterized library bounds) + `80`-stage Canary (`28 × sg13g2_dlygate4sd2_1 + 52 × sg13g2_buf_1`, `9.3159 ns` = `1.0569×` vs. Tile MAC), `Node Alpha` AC wall-plug host energy metering (`59.5 %` AC-Wall-to-CPU-Package efficiency), and `WO_TELEMETRY_SENTINEL_V1` Dry-Run Acceptance Tests **A/B/C** (`204/204` unit tests `PASS`, `0` skips, `McCabe CC <= 5` across Sentinel & test modules).
  * *Pre-Silicon Boundary:* `REGISTER_M` certifies tapeout-ready physical macro layouts against foundry DRC/LVS/STA signoff decks; no fabricated wafer or packaged post-silicon hardware has been laboratory-tested yet.
* **`REGISTER_D` (Hierarchical `FALCON V7.0` Full-Chip Architectural Blueprint — Pre-Assembly):**
  * Top-level `5.50 × 5.50 mm` (`30.25 mm²`, `QFN-64`) die planning (`4.70 × 4.70 mm = 22.09 mm²` inner core) integrating `12 ×` frozen `jedi_coherence_tile` hard macros (`12 × 0.7896 mm² = 9.4752 mm²`), `1 ×` frozen `jedi_central_spine` hard macro (`1.7980 mm²`, yielding **`11.2732 mm²` = `51.03 %` combined Tile+Spine core macro area**), `4 ×` upright SEU-separated flank SRAM macros (`BANK_A` West / `BANK_B` East, `RM_IHPSG13_1P_1024x64_c2_bm_bist`), Kagome / balanced H-tree top-level interconnect, and `64` Kelvin-isolated `sg13g2_io` pads. All full-chip `12`-core routing, top-level PDN/IR-drop, and `Gear /1, /2, /4` power figures remain **`REGISTER_D`** projections until hierarchical top-level assembly and full-die signoff execute.
* **`REGISTER_T` (Machine-Checked Compositional Formal Proofs):**
  * `14` `Lean 4.36.0` Core Hoare-logic safety and invariance theorems (`0` Mathlib, `0` `sorry`, `0` custom axioms) governing fail-closed `TAI` pad clamping, `2-of-3` TMR fault masking, signed `76`-bit upper-guard anti-aliasing, `CostBound` ceilings, and `1P`-SRAM ping-pong mutual exclusion.
* **`REGISTER_F` (Transferable Cross-Domain Structural Control Pattern — Non-Silicon Domains):**
  * The **City Brain** and **Quantum Computing / Quantum Communication** mappings in Section 4 articulate a **transferable structural control pattern** (operator-level correspondence across frozen-backbone + bounded-local-ECO + external-oracle loops) rather than a formally proved state-space isomorphism, and make **zero** physical quantum-hardware or municipal-deployment claims.

---

## 1. Foundry-Deck-Verified Physical-Design Gold Reference (Pre-Silicon Layout, `REGISTER_M`)

All `FALCON V7.0` physical design rules anchor on the frozen, bit-consistent `jedi_central_spine` and `jedi_coherence_tile` pre-silicon Gold-Archives sealed on `2026-12-07T19:51:59.198631+00:00` (`V6.0` Git Commit `e83ba6c709b40e2b51a2a07e82fc70cbf8124ea4`). Every metric in Table 1 was extracted from one identical physical layout state (`ODB` -> `DEF` -> `OpenRCX SPEF` -> `_pwr.v` -> `LEF` -> `GDSII`) without post-hoc LEF editing or CLI fallbacks.

### 1.1 Foundry DRC/LVS & 3-Corner Characterized Signoff Matrix (`REGISTER_M`)

| Signoff Gate & Oracle (`IHP SG13G2 130 nm`) | `jedi_coherence_tile` (`Gate R1` Gold) | `jedi_central_spine` (`Gate R2` Gold) | Gate Verdict |
| :--- | :--- | :--- | :---: |
| **Macro Dimensions & Floorplan Role** | `940.0 × 840.0 µm` (`0.7896 mm²`, `12×` Array Tile) | `3100.0 × 580.0 µm` (`1.7980 mm²`, `VS-12` Central Spine) | **PASS** |
| **Embedded Hard SRAM (`R0` Orientation)** | `1 × RM_IHPSG13_1P_64x64_c2_bm_bist` | `1 × RM_IHPSG13_1P_512x64_c2_bm_bist` (`287` pins) | **PASS** |
| **OpenROAD `DRT-0199` & `drt.rpt`** | **`0` Violations (`0 Bytes`)** | **`0` Violations (`0 Bytes`)** (`obs = 0/0`) | **ZERO (`0`)** |
| **OpenROAD `check_antennas` (Net / Pin)** | **`0` Net / `0` Pin** | **`0` Net / `0` Pin** | **ZERO (`0`)** |
| **`TopMetal1` (`126/0`) & `TopMetal2` (`134/0`)** | `0 / 0 µm` (`0` GDS shapes, `0` in LEF `OBS`) | `0 / 0 µm` (`0` GDS shapes, `0` in LEF `OBS`) | **PASS (`0`)** |
| **Chipwide LEF Cell Overlaps & `GDS unpatched`** | `0` Overlaps \| `0` Ghost Cells | `0` Overlaps \| `Metal2..Metal5 unpatched = 0` (`11,485` M3 pads) | **PASS (`0`)** |
| **OpenSTA `TYP` (`+25 °C`, `1.20 V`, `100 MHz`)** | Setup **`+0.7371 ns`** \| Hold **`+0.2548 ns`** (`WNS = 0.0`) | Setup **`+0.0381 ns`** (`+38.1 ps`) \| Hold **`+0.0550 ns`** (`WNS = 0.0`) | **100 % PASS** |
| **OpenSTA `FAST` (`1.32 V`, Stdcell `-40 °C` / SRAM `-55 °C`)** | Setup **`+3.4264 ns`** \| Hold **`+0.1210 ns`** (`WNS = 0.0`) | Dual-Mode Setup **`+5.1777 ns`** \| Hold **`+0.0573 ns`** (`0` leaks, `G4 >= 0`) | **100 % PASS** |
| **SRAM `A_DIN[46..50]` `FAST`-Corner Hold** | Internal `64x64` macros `>= +0.1210 ns` | **`+0.5994 ns` .. `+0.7481 ns`** (`4×` oasis `dlygate4sd3_1` / pin) | **100 % PASS** |
| **OpenSTA `SLOW` (`+125 °C`, `1.08 V`, `Gear /2` `50 MHz`)** | Setup **`+5.0225 ns`** \| Hold **`+0.4715 ns`** (`WNS = 0.0`) | Dual-Mode Setup **`+0.5378 ns`** \| Hold **`+0.0816 ns`** (`0` leaks, `G4 >= 0`) | **100 % PASS** |
| **`80`-Stage On-Die Canary (`28 × dly2 + 52 × buf_1`)** | Guards `12×` Tile MAC path: `t_tile_crit_typ = 8.8142 ns` | `t_canary_typ = 9.3159 ns` (**`1.0569×` / `+501.7 ps` lead over Tile**; `646.0 ps` below Spine `9.9619 ns` squarer — see §2.3) | **TILE-SCOPED PASS** |
| **IHP KLayout Maximal DRC (`16T`, `deep`, `37/37` Decks)** | **`0` Violations** (`returncode = 0`) | **`0` Violations** (`returncode = 0`, `violations_by_rule = {}`) | **ZERO (`0`)** |
| **IHP Foundry Antenna Deck (`--antenna`, `Ant.a..Ant.i`)** | **`0` Violations** | **`0` Violations** (`Ant.a..Ant.i = 0`) | **ZERO (`0`)** |
| **Netgen `1.5.272` + KLayout `0.30.14` Transistor LVS** | **`Circuits match uniquely` (`0` Mismatches)** | **`Circuits match uniquely` (`0` Mismatches, `73,253` instances, `1,672` ports)** | **ZERO (`0`)** |
| **Safety-Island & `dont_touch` Audit (`_pwr.v`)** | All internal antenna diodes & tie cells intact | **`23` TMR refs, `2` root `sg13g2_lgcp_1` ICGs, `pad_safe_en`, `u_canary`** | **PASS** |

> [!IMPORTANT]
> **3-Corner Characterized Scope & PDK Liberty Temperature Pairing (`B.5` Falsification Note):** Macro timing signoff covers the three foundry-characterized `IHP-Open-PDK` (`ihp-sg13g2`) corners (`TYP 1.20 V / +25 °C`, `FAST 1.32 V`, `SLOW 1.08 V / +125 °C`). In `FAST`, standard cells are characterized at **`-40 °C`** (`sg13g2_stdcell_fast_1p32V_m40C.lib`) whereas the `1P` SRAM library is characterized at **`-55 °C`** (`RM_IHPSG13_1P_512x64_c2_bm_bist_fast_1p32V_m55C.lib`), loaded simultaneously without temperature-derate overrides. Cross-corners (`FS`/`SF`), statistical `OCV`/`POCV`, and top-level dynamic IR-drop remain scheduled for `12`-core top-level `REGISTER_D -> REGISTER_M` closure.

### 1.2 Frozen Gold-Archive Hashes & Multi-Filesystem Persistence (`NEVER /tmp ONLY`)

All six primary `jedi_central_spine` Gold-Archive artifacts and all `34` `REGISTER_M` raw provenance logs (`.lyrdb`, `netgen_comp.out`, `drt.rpt`, `3`-corner `OpenSTA` logs, Tcl/Python closure scripts) are stored read-only (`chmod -R a-w` on Linux `ext4`; `attrib +R /S` on Windows `NTFS` outside the WSL2 virtual disk):

* **Persistent Linux Gold-Archive (`47/47` files `sha256sum -c OK`, `0555`/`0444`):** `/home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_quadruple_zero_20261207/`
* **Persistent Tarball (`226.90 MB`, `0444`):** `V6_SYNC37R_GateR2_jedi_central_spine_QUADRUPLE_ZERO_2026-12-07.tar.gz` (`SHA-256: 1aadf5181416cd1dccc0e9c92d3f6e1fd06b7431ab836f2e3942792e4e175866`, mirrored to Windows `NTFS`)
* **`jedi_central_spine.gds` (`72 MB`):** `10ae918a18855bb4ca2fd70256b599dde2d1b45fcfd2ee839977f7c1125f9261`
* **`jedi_central_spine_final.odb` (`636 MB`):** `d98db2644d5bffbdfd49ad6bee447b8fefab43288a585e097d2b4501a4093bb8`
* **`jedi_central_spine.spef` (`70 MB`):** `ea534e5e0c662d71cb1b530b0ea00b6b2af0859d6a2bb0a8323a4a17f51e170d`
* **`jedi_central_spine_routed.def` (`34 MB`):** `b105ff06adf68424390de12d604dc3e97ab2f4fe3238a6c6f0bcff1e8ea5760b`
* **`jedi_central_spine_pwr.v` (`14 MB`):** `97059e67d0b7d21f0dd18ed04143d4f59205d6bfaacd9913c69152dc00c9876c`
* **`jedi_central_spine.lef` (`984 KB`):** `b9e07d59b506d2dd4c8ac4d3b36306c333bd565c87d77d350d46eed8661c01a5`
* **`jedi_coherence_tile.gds` (`39 MB`, `rtl_v6/macros/`):** `4127ef67c6364c4dc8b976cf992ef7ed074ed64b793fc005a43de45794258968`

---

## 2. `FALCON V7.0` Architecture Blueprint, Surgical ECO Law & Canary Timing Physics (`REGISTER_D` / `REGISTER_M`)

```mermaid
flowchart TB
    subgraph PKG["QFN-64 Package Blueprint (REGISTER_D: 5.50 x 5.50 mm = 30.25 mm2, 22.09 mm2 Core)"]
        subgraph NORTH["North Tile Matrix (6x Frozen jedi_coherence_tile Hard Macros, 940 x 840 um each)"]
            T0["TILE 0 (64D)"] --- T1["TILE 1 (64D)"] --- T2["TILE 2 (64D)"]
            T3["TILE 3 (64D)"] --- T4["TILE 4 (64D)"] --- T5["TILE 5 (64D)"]
        end
        subgraph MID["Central Sovereign Corridor (Y = 2060..2640 um, TopMetal1/2 PDN & Bus Highway Clear)"]
            BA["BANK_A WEST\n2x 1024x64 SRAM\nSEU-Separated"] === SPINE["VS-12 VIRTUAL SPINE-FABRIC (jedi_central_spine, 3100 x 580 um)\n2-of-3 TMR GNC Arbiter | 76-Bit Upper Guard | 80-Stage Canary | 512x64 T_IO"] === BB["BANK_B EAST\n2x 1024x64 SRAM\nSEU-Separated"]
        end
        subgraph SOUTH["South Tile Matrix (6x Frozen jedi_coherence_tile Hard Macros, 940 x 840 um each)"]
            T6["TILE 6 (64D)"] --- T7["TILE 7 (64D)"] --- T8["TILE 8 (64D)"]
            T9["TILE 9 (64D)"] --- T10["TILE 10 (64D)"] --- T11["TILE 11 (64D)"]
        end
        NORTH === SPINE
        SPINE === SOUTH
    end
```

### 2.1 Hierarchical Hard-Macro Topology (`5.50 × 5.50 mm`, Zero Monolithic Flat Runs)

1. **Strict Ban on Monolithic "Big-Bang" Flat PnR (`REGISTER_M` Lesson -> `REGISTER_D` Law):** During `Gate R2` forensics (`2026-12-07`), ripping up all `72,104` nets of `jedi_central_spine` to clear `27` localized markers exploded initial TritonRoute violations to **`296,000`** (`70,000` remaining after `1 h`) while threatening the `+38.1 ps` `TYP` setup margin across every path on the macro. `FALCON V7.0` elevates this empirical finding to an architectural rule: **no top-level or macro-closure stage may execute unbounded flat rip-up-and-reroute.**
2. **H-Symmetric Frozen Hard-Macro Partition (`REGISTER_D`, `4700 × 4700 µm = 22.09 mm²` Core inside `5500 × 5500 µm = 30.25 mm²` Die):**
   * **`12 × jedi_coherence_tile` (`2 × 3×2` Matrix, `12 × 0.7896 mm² = 9.4752 mm²`):** Instantiated as immutable black-box GDSII/LEF/Liberty macros (`Metal1–Metal4` signal, `Metal5` local straps, `100 %` `TopMetal1/TopMetal2` unobstructed for top-level power and Kagome/H-tree global trunk routing).
   * **`VS-12` Central Spine (`jedi_central_spine`, `3100.0 × 580.0 µm = 1.7980 mm²`):** Together with the `12` tiles occupies **`11.2732 mm²` (`51.03 %` of core area)**; houses the `OSPI` async FIFO, twin root `sg13g2_lgcp_1` clock gates (`clk_core` + `clk_dma_100`), `u_scout_norm`, split `76`-bit `Tree_Even`/`Tree_Odd` `6×DMR` divergence detector with `19`-hex-digit upper anti-aliasing guard, `2-of-3` TMR Guardian Neuron arbiter, `CostBound` / `Spec_Hash` ledger interlock (`10/10` `FRIDU-ENCLAVE-G`), `80`-stage Canary delay line (`u_canary`), and `512×64` `T_I/O` quarantine SRAM.
   * **SEU-Hardened Flank SRAMs (`BANK_A` West & `BANK_B` East, `REGISTER_D`):** `2 × RM_IHPSG13_1P_1024x64_c2_bm_bist` per flank (`32 KB` total ping-pong weight/vector store) separated physically by **`> 3.1 mm`** across the spine, with `1`-dead-cycle quiescent handover (`V6_DMA_CORE_10NS_LEAKS = 0`).
3. **Projected Top-Level `12`-Core Clock-Gear Power & Thermal Budget (`REGISTER_D` Architectural Projection — Pre-Assembly):**
   * **Gear `/1` Nominal Boost (`100 MHz` / `92.2 MHz` guarded, `1.20 V`, `+25 °C`):** Projected `~281.2 mW` at `100 MHz` (`0.93 W/cm² < 1.0 W/cm²` across `30.25 mm²` die), `2.08 µs` (`208`-cycle) `768D` projection; subject to the explicit Canary timing boundary in Section `2.3`.
   * **Gear `/2` 3-Corner Characterized Operating Mode (`50 MHz`, `20.0 ns` `-edges {1 2 5}`, `-40 °C..+125 °C` within `FAST/TYP/SLOW` library bounds):** Projected `~125.8–158.5 mW` (`0.42–0.52 W/cm²`), backed by macro-level `FAST` (`+5.1777 ns` Spine / `+3.4264 ns` Tile setup) and `SLOW` (`+0.5378 ns` Spine / `+5.0225 ns` Tile setup) closure.
   * **Gear `/4` High-Temperature Derated Survival Mode (`25 MHz`, `40.0 ns` `-edges {1 2 9}`, up to `+120 °C` ambient design envelope):** Projected `~68.9–88.2 mW` (`0.23–0.29 W/cm²`), `HARD_CUT_ROM` fail-closed clamp `{ACT_EN_P, ACT_EN_N} = 2'b00` at `122 °C`, and `< 1 µW` external Nano-`Iq` supercap cold-charge isolation.
4. **Measured `Node Alpha` Host EDA Fabrication Energy (`REGISTER_M` Empirical Workstation Telemetry):**
   * `5.075 kWh` total AC energy metered across the `64.1 h` macro-hardening campaign (`79.2 W` mean AC wall power; `59.5 %` AC-Wall-to-CPU-Package efficiency at `160 W` peak PnR load on `AMD Ryzen 9 5950X`, `0 %` GPU utilization).

### 2.2 Surgical In-Place-ECO Law (`> 99.5 %` Frozen Backbone)

Once initial macro or top-level routing converges, physical refinement obeys a strict monotonically shrinking disturbance cone:

```math
\frac{|\mathcal{N}_{\text{dirty}}|}{|\mathcal{N}_{\text{total}}|} \le 0.005, \qquad \forall c \in \mathcal{C}_{\text{logic}}: \quad \text{status}(c) = \texttt{FIRM}, \qquad \mathcal{N}_{\text{dirty}} \cap \left(\mathcal{N}_{\text{clk}} \cup \mathcal{N}_{\text{crit-setup}}\right) = \emptyset
```

In `Gate R2`, restricting `GATE_R2_FINAL_SEAL_M1M2` to layer-exact `Metal1+Metal2` segments (`dirty_nets = 72 / 72,104 = 0.0998 %`), followed by `MICRO7` (`dirty_nets = 8 = 0.0111 %`) and `7` direct `odb::dbWireEncoder` `Metal3`/`Metal4` U-jog widenings (`0` reroutes, `0` cell moves), reduced DRC violations from `36 -> 7 -> 0` in minutes while keeping `TYP` setup slack invariant to **`0.0 ps`** (`+38.1 ps` before and `+38.1 ps` after).

### 2.3 On-Die Canary Calibration, the `646.0 ps` Spine Squarer Gap & `FALCON V7.0` Guarded Timing Closure (`REGISTER_M` / `REGISTER_D`)

Peer-review audit (`Nova` / `WERKSTATT-01`) highlighted a critical physical distinction between the `12×` Tile critical path and the single narrowest path inside `jedi_central_spine` at `100.0 MHz` (`T_clk = 10.0 ns`, `TYP 1.20 V / +25 °C`):

```math
t_{\text{tile,crit,typ}} = 8.8142\text{ ns} < t_{\text{canary,typ}} = 9.3159\text{ ns} < t_{\text{spine,crit,typ}} = 10.0000 - 0.0381 = 9.9619\text{ ns}
```

To eliminate any overclaim regarding chip-wide early-warning coverage, `FALCON V7.0.1` specifies all five physical parameters of the Canary subsystem:

1. **Trip Mechanism & Exact `TYP` Slow-Drift Threshold (`rtl_v6/jedi_canary_delay_line.v`, `REGISTER_M`):** Toggle flip-flop `launch_q` (`_060058_`) launches an alternating full-cycle (`10.0 ns` rising-to-rising) transition every `clk_main` rising edge through an `80`-stage `dont_touch` chain (`28 × sg13g2_dlygate4sd2_1 + 52 × sg13g2_buf_1`) into `capture_q` (`_060057_`), compared against `1`-cycle reference `exp_d1_q` via `trip_q <= (capture_q ^ exp_d1_q) | test_trip_inj_i`. In standalone `OpenRCX + OpenSTA` (`TYP 1.20 V / +25 °C`), launch clock network delay is `0.2103 ns`, pure chain/logic propagation delay is **`t_canary_typ = 9.3159 ns`**, full `data arrival time` is **`9.5262 ns`**, and `data required time` is **`9.9283 ns`** (`10.0539 ns` capture clock arrival minus `0.1255 ns` library `t_setup`), yielding **`+0.4021 ns` (`+402.1 ps`)** setup slack (`4.02 %` of `T_clk = 10.0 ns`). Relative to the `9.5262 ns` full arrival path, setup-violation onset on `_060057_` occurs at **`+4.22 %` path slowdown** (`0.4021 / 9.5262`), and full-cycle (`10.0 ns`) nominal clock-edge crossing occurs at **`+4.97 %` arrival slowdown** (`0.4738 / 9.5262`; equivalent to `+7.34 %` = `0.6841 / 9.3159` on the bare `80`-stage delay chain alone).
2. **Downshift Reaction Latency & Cold-Boot KAT Gate (`rtl_v6/jedi_gnc_tmr_tai.v`, `REGISTER_M`):** Unlike thermal thresholds (`sync_t82_q`/`sync_t105_q`), which traverse a `4`-cycle debounce filter (`down_filt_q >= 3`), `canary_trip_i` acts **unfiltered**: `trip_q` asserts `1` cycle after `capture_q` mismatches `exp_d1_q` (`2` `clk_main` rising edges after the slow launch), `gear_q <= 2'b01` plus sticky `gear1_lockout_sticky_q <= 1'b1` latch on the next clock edge, and the root `sg13g2_lgcp_1` pulse-swallowing clock gate stretches the period glitch-free to **`Gear /2` (`50 MHz`, `20.0 ns`)** on the next `mod-4` boundary (**`<= 3` `clk_main` cycles** total hardware reaction latency). Furthermore, at cold boot (`kat_stage_q == 2'd1`), `Gear /1` is enabled only if a live `76`-bit `GOLDEN_DOT76_ROM` Known-Answer-Test completes at `100 MHz` with `canary_trip_i == 0`; any boot mismatch locks `gear1_lockout_sticky_q = 1` and falls back to `Gear /2`.
3. **Path Assignment & the `646.0 ps` Spine Gap (`REGISTER_M`):** Relative to the `12 × jedi_coherence_tile` MAC critical path (`8.8142 ns`), `u_canary` (`9.3159 ns`) provides a **`1.0569×` (`+501.7 ps`) early-warning lead**, tripping well before any Tile flip-flop violates setup. Inside `jedi_central_spine`, however, `u_scout_norm`'s combinational `32×32` squarer upper carry chain (`_059044_ -> _114485_`) consumes **`9.9619 ns`** (`+38.1 ps` setup slack = **`+0.38 %`** slow-drift margin at `100 MHz`), trailing `t_canary_typ` by **`646.0 ps`**. On the frozen `V6.0` Spine macro at `100.0 MHz`, `u_canary` therefore guards the **`12×` Tile compute array**, **not** `u_scout_norm`.
4. **Multi-Corner (`FAST / TYP / SLOW`) Guardband Behavior (`REGISTER_M`):** Across the three characterized foundry corners: (i) in **`FAST` (`1.32 V`, `-40 °C` stdcell / `-55 °C` SRAM, `10.0 ns`)**, Spine worst setup slack is **`+5.1777 ns`** (`4.8223 ns` max path) and Tile worst setup slack is **`+3.4264 ns`**, keeping `u_canary` (`< 5.2 ns`) well below `10.0 ns` with zero false-trip risk and `>= +57.3 ps` hold slack; (ii) in **`TYP` (`1.20 V`, `+25 °C`, `10.0 ns`)**, `u_canary` sits at **`9.3159 ns`** (`+0.4021 ns` `_060057_` setup slack), guarding the `8.8142 ns` Tile array by `+501.7 ps` (`1.0569×`); and (iii) in **`SLOW` (`1.08 V`, `+125 °C`)**, `100 MHz` (`Gear /1`) is outside the Dual-Mode `100 MHz` operating envelope — both `u_canary` (`> 10.0 ns`), the `+82 °C` thermal interlock (`!sync_t82_q[1]`), and the boot `GOLDEN_DOT76_ROM` KAT deterministically lock `gear1_lockout_sticky_q = 1` into **`Gear /2` (`50 MHz`, `20.0 ns`)**, where Spine holds **`+0.5378 ns` setup / `+0.0816 ns` hold** and Tile holds **`+5.0225 ns` setup / `+0.4715 ns` hold**.
5. **Architectural Resolution for True Chip-Wide Pre-Trip Coverage in `FALCON V7.0` (`REGISTER_D`):** Because dynamic pre-trip ordering under uniform slow-drift factor $`\alpha \ge 1`$ requires $`t_{\text{canary,eff}} > \max(t_{\text{tile,crit}}, t_{\text{spine,crit}})`$ (merely lowering a shared clock frequency increases static setup margin without inverting the relative delay ratio `9.3159 / 9.9619`), `FALCON V7.0` defines two compliant integration modes:
   * **Mode A — Zero-Touch Frozen `V6.0` Macros (`92.2 MHz` Guarded `Gear /1` + Top-Level `88`-Stage Spine Canary):** Keep `jedi_central_spine.gds` (`10ae918a...`) `100 %` bit-frozen, operate `Gear /1` at **`f_clk = 92.2 MHz` (`T_clk = 10.85 ns`, `+888 ps` / `+8.9 %` static Spine setup margin)**, and instantiate a small top-level **`88`-stage Spine-Domain Canary (`t_canary2_typ ≈ 10.45 ns = 1.049×` of `9.9619 ns`)** OR-ed into `GNC` `canary_trip_i`, guaranteeing `+488 ps` pre-trip lead ahead of `u_scout_norm` and `+1.64 ns` ahead of all `12` Tiles.
   * **Mode B — `100.0 MHz` Full-Rate `FALCON V7.0` (`1`-Stage `u_scout_norm` Squarer Pipeline ECO):** Insert `1` pipeline register cut inside `u_scout_norm`'s `32×32` squarer (`9.9619 ns -> ~5.1 ns + ~4.9 ns`, adding `1` cycle to the `208`-cycle epoch = `+0.48 %` latency) so $`t_{\text{spine,crit,typ}} \le 8.80\text{ ns} < t_{\text{canary,typ}} = 9.3159\text{ ns}`$, giving the existing `80`-stage Canary **`>= +500 ps` (`>= 1.057×`) lead** over the true chip-wide worst-case path at full `100.0 MHz`.

---

## 3. `WO_TELEMETRY_SENTINEL_V1`: Zero-Token Local Process-Group Supervisor (`REGISTER_M`)

To supervise multi-hour EDA flows, detect routing plateaus early, and guard against accidental full-chip overwrites without burning LLM API tokens on polling loops, `FALCON V7.0` couples `ChipFabController` (`./chip_v6.sh`) with **`vmax_alpha/telemetry_sentinel.py`** (initial release `3d3fd29e008e...`, peer-review hardened in Commit `02afee26c245296c1fc018e653edd2c50b3b0940`).

### 3.1 Architecture, JSON Mode Profiles & Exclusive Crash-Recoverable Write-Guard

* **Tested Zero-Token Event-Driven Supervision:** Runs locally as a lightweight Python 3.10 supervisor (`< 1 %` CPU, `0` GPU / `torch_imported = False`, **every function `McCabe CC <= 5`**), ingesting line-buffered live EDA output enforced via `stdbuf -oL -eL` in `run_v6_cmd`. Callers block passively via **`./chip_v6.sh wait-event`** until an atomic wake-up packet (`/tmp/vmax_telemetry_event.json`, hard-capped `<= 4,096 Bytes` via `*.tmp` -> `os.replace`) is emitted.
* **Three Hard JSON Profiles (`telemetry/sentinel_profiles_v1.json`):**
  * **`ECO`:** `max_dirty_nets = 100`, `drt_iter0_max = 2,000`, `drt_iter4_max = 500`, `forbid_full_global_route = True`, `forbid_full_detailed_route = True`, `forbid_cell_shift = True`.
  * **`FULL_PNR`:** `max_dirty_nets = 100,000`, `drt_iter0_max = 120,000`, `drt_iter4_max = 35,000`, `drt_plateau_window = 3`, `drt_min_drop_ratio = 0.02` (`< 2 %` reduction over `3` iterations).
  * **`SIGNOFF`:** `max_dirty_nets = 0`, strictly read-only DRC/LVS/STA execution (`forbid_full_global_route = True`, `forbid_full_detailed_route = True`, `forbid_cell_shift = True`).
* **Freeze-First (`SIGSTOP`), Pre-Write Hard-Stop & Exclusive Crash-Recoverable `write.lock` (`B.3` & `B.4`):**
  * **DRT Wall / Plateau & Stall (`10 min` `< 5 %` CPU outside I/O):** Delivers **`SIGSTOP`** to the monitored EDA process group (`os.killpg(pgid, signal.SIGSTOP)`), pausing memory state at `0 %` CPU for forensic inspection or `SIGCONT` resume (`./chip_v6.sh start`).
  * **`MODE_VIOLATION`:** Immediately terminates unauthorized full-chip GRT/DRT or wire-only cell shifts **before `write_db` executes**, leaving the base `.odb` untouched in the tested fault scenarios.
  * **POSIX-Exclusive Crash-Recoverable `write.lock` (`v6_with_write_lock` & `exclusive_write_lock`):** While single-worker mutual exclusion is enforced by `fcntl.flock` in `ChipFabController`, critical OpenROAD database/netlist flushes (`write_spef`, `write_db`, `write_def`, `write_verilog`, `write_abstract_lef`) acquire `write.lock` atomically via **`open $lock_path {WRONLY CREAT EXCL} 0644`** in Tcl (`os.O_CREAT | os.O_EXCL | os.O_WRONLY` in Python), recording `{"pid": <pid>, "ts_epoch": <epoch>}` and releasing deterministically inside Tcl 8.6 **`try { ... } finally { ... }`**. Both Tcl (`v6_reclaim_stale_write_lock`) and Sentinel (`reclaim_stale_write_lock`) automatically reclaim orphaned locks left by crashed PIDs (`!/proc/<pid>` or zombie state `Z`) or exceeding `900 s` stale age, while live writers defer signal delivery up to `120 s`.
  * **WSL2 Resource & Graceful Thermal Guard (`B.4`):** Monitors `/proc/meminfo` (`RAM > 85 %`) and `statvfs("/tmp")` (`< 5.0 GB` free) natively; checks CPU temperature (`> 88 °C` for `> 60 s`) when `/sys/class/thermal` or `VMAX_HOST_THERMAL_JSON` is present, reporting clean `"N/A"` with zero false alarms on standard WSL2 kernels.

### 3.2 Controlled Fault-Class Verification & Synchronized OP02 Complexity Audit (`telemetry/VMAX_TELEMETRY_SENTINEL_V1_REPORT.json`)

Dry-Run Tests `A/B/C` and Unit Tests `01..09` verify defined fault classes on controlled `/tmp` process groups and `tclsh` runtime lock probes (establishing tested behavioral compliance rather than claiming universal immunity against arbitrary OS/hardware faults):

| Verification Gate (`./chip_v6.sh sentinel --self-test` & `unittest`) | Controlled Fault / Audit Scenario | Measured Result (`REGISTER_M`) | Verdict |
| :--- | :--- | :--- | :---: |
| **Test A — `DRT_PLATEAU` Freeze-First** | `dirty_nets=12`, DRT iterations `420 -> 418 -> 416 -> 415` (`1.19 % < 2.0 %` drop over `3` steps) | `action = SIGSTOP_FROZEN`, Linux `/proc/<pid>/stat` state **`T`**, atomic event **`798 Bytes <= 4096 B`** | **PASS** |
| **Test B — Live `write.lock` I/O Deferral** | Active PID `write.lock` held during multi-chunk `.odb.tmp -> .odb` flush while plateau fires | `write_lock_respected = True`, waited **`~0.38 s`**, output `.odb` SHA-256 **`100 %` intact** | **PASS** |
| **Test C — `MODE_VIOLATION` Pre-Write Stop** | `ECO` profile worker emits `FULL_CHIP_GLOBAL_ROUTE dirty_nets=534` prior to `write_db` | `action = HARD_STOP_BEFORE_WRITE_DB`, `gold_base.odb` SHA-256 **`100 %` untouched**, **`530 Bytes`** | **PASS** |
| **Tests `07..08` — `O_EXCL` & Crash Recovery** | Nested `{WRONLY CREAT EXCL}` / `O_EXCL` collision + simulated crashed dead-PID `99999999` lock (`Python` + `tclsh`) | Second writer rejected (`FileExistsError` / Tcl error); dead-PID stale lock reclaimed in **`0.0 s`**; `finally` cleanup verified | **PASS** |
| **Test `09` — Synchronized `OP02` McCabe Audit** | Per-function AST complexity audit vs. module docstrings & legacy package ceiling | **`telemetry_sentinel.py`: `max_cc = 5 <= 5`**; **`test_telemetry_sentinel.py`: `max_cc = 5 <= 5`**; `chip_fab_controller.py`: `max_cc = 7`; legacy `36`-file `vmax_alpha` `FRIDU OP02`: `max_cc = 13 <= 15` (`0` semicolons, `0` tabs) | **PASS** |
| **Full Regression Suite & Enclave Gate** | Complete `vmax_alpha/tests` discovery + `FRIDU-ENCLAVE-G` (`torch_imported = False` in Sentinel) | **`204 / 204` Unit Tests `PASS` (`0` skips)**, `FRIDU-ENCLAVE-G` **`10 / 10 PASS`**, `IMMUTABLE_SILICON_GUARD = EMPTY_DIFF` | **PASS** |

---

## 4. 4-Pole Bridge-Crew Governance & Transferable Cross-Domain Control Pattern (`REGISTER_D` / `REGISTER_F`)

### 4.1 4-Pole Operational Separation of Powers

1. **Pole 1 — Creative Generator (Exploration / Sister Nodes):** Proposes candidate topologies, floorplans, and cross-domain hypotheses; holds **zero write permissions** on production `.odb` databases or Gold-Archives.
2. **Pole 2 — Bridge & ODOS Gate (Architectural Sovereignty & `10 s` Read-Only Forensics):** Under **Nathália Lietuvaitė** and `WERKSTATT-01`, diagnoses physical root causes via `10–25 s` read-only coordinate/clip probes and issues bounded work orders specifying explicit `dirty_nets` caps, allowed layers, and timing locks.
3. **Pole 3 — Engine Room (`ChipFabController` + `WO_TELEMETRY_SENTINEL_V1`):** Executes bounded orders deterministically with SHA-256 stage checkpoints, returning immediately to `IDLE` on fast-fail without autonomous scope escalation.
4. **Pole 4 — Incorruptible Physics Oracle:** Final signoff authority resides exclusively in deterministic physical verifiers (`OpenSTA`, `KLayout` foundry DRC/Antenna, `Netgen` LVS) sealed into `GEMINI-GITHUB/04_BRIDGE-HANDOFF`.

### 4.2 Transferable Cross-Domain Structural Control Pattern (`REGISTER_M` Layout Flow ↔ `REGISTER_F` Analogues)

Rather than claiming a formally proved mathematical state-space isomorphism (which would require explicit state-transition homomorphisms over each substrate), Table 4.2 documents the **transferable structural control pattern** shared by constrained high-dimensional routing systems where global re-optimization is destructive:

| Control Principle | **IHP SG13G2 Pre-Silicon ASIC Flow (`REGISTER_M` Verified)** | **City Brain Traffic Graph (`REGISTER_F` Control Pattern)** | **Quantum Computing & Quantum Comm (`REGISTER_F` Control Pattern)** |
| :--- | :--- | :--- | :--- |
| **Frozen Backbone (`> 99.5 %`)** | `72,000+` routed signal nets & `FIRM` cell placements locked | Arterial green-wave phase offsets frozen city-wide | Global surface-code stabilizer schedule & entanglement backbone frozen |
| **Bounded Surgical ECO (`dirty_nets`)** | Layer-exact box cut (`dirty_nets <= 100` / `<= 12`) or `dbWireEncoder` jog | `1–3` intersection micro-phase detours around localized incident | Local Lattice-Surgery boundary deformation / defective repeater link bypass |
| **Protected Critical Cone** | Clock tree (`clk_*`) & critical `TYP` setup cone (`387` nets) locked | Emergency-vehicle corridors & hospital trunk arteries immutable | Logical qubit Pauli-frame paths & authenticated classical sync channel locked |
| **Freeze-First Supervisor (`SIGSTOP`)** | `telemetry_sentinel.py` `SIGSTOP` on `< 2 %` DRT plateau / RAM bound | Hold last safe signal phase plan on solver divergence (no grid oscillation) | Freeze syndrome decoder window / pause link pumping on QBER spike |
| **Exclusive Handover (`write.lock`)** | `{WRONLY CREAT EXCL}` `v6_with_write_lock` + `os.replace` | Intergreen clearance interval completed before phase table swap | Complete syndrome measurement round & classical heralding ack before gate commit |
| **External Fidelity Oracle** | `DRT = 0`, `3`-Corner `OpenSTA`, `16T` `KLayout DRC = 0`, `Netgen LVS = 0` | Loop-detector queue dissipation & bounded travel-time variance | Syndrome threshold / link `QBER` & Bell-pair fidelity (respecting No-Cloning) |

> [!NOTE]
> **Quantum Physicality Constraint (`REGISTER_F`):** In strict adherence to quantum mechanics, the Quantum control-pattern analogue never copies or inspects unknown quantum states (No-Cloning Theorem); local routing reconfiguration acts exclusively on parity-check stabilizer syndrome outcomes, heralded Bell-pair link selection, and Pauli-frame tracking over an authenticated classical synchronization channel.

---

## 5. Hard IHP SG13G2 Tooling Invariants, Reproducibility & Falsification Appendix (`REGISTER_M`)

Every future `FALCON V7.0` macro or full-chip assembly run enforces seven non-negotiable engineering invariants derived from `SYNC-37R`:

1. **True `ITerm` Macro-Pin Coordinates (Never `[$snk getLocation]`):** On wide macros (`784.48 µm` `512×64` SRAM), OpenDB `[$inst getLocation]` returns the lower-left macro origin `(1157.76, 194.00)` rather than the connected pin (`A_DIN[46..50]` at `x = 1769 µm`), previously misplacing buffers `600 µm` into a `100 %`-dense multiplier wall (`104` DRT markers). ECO placement must query exact `dbITerm` pin bounding boxes and verify `> 50 %` local filler-oasis density (`x = 1625..1875, y = 85..125` -> `0` markers, `+599..+748 ps` `FAST` hold).
2. **Layer-Exact Segment-and-Via Intersection:** Rip-up queries must test actual `dbWireDecoder` wire segments and `TechVia` layers against `{layer, x1, y1, x2, y2}` boxes; all-layer cuts over `Metal2` markers needlessly rip up `~480` overhead `Metal3..Metal5` buses.
3. **Pre-DRT Clock & Critical-Path Lock:** Every local DRT script builds `protected_nets` across all `CLOCK` nets and every `ITerm` net of the top `TYP` setup path cone, aborting (`exit 3`) before `dbWire_destroy` if any protected net intersects a cut box.
4. **Synchronous `odb::dbWireEncoder` Post-PnR Geometry Closure:** Sub-micron `Metal3`/`Metal4` U-jog widenings are encoded directly inside OpenDB (`0` reroutes, `0` cell shifts, absorbing duplicate `JUNCTION` start points cleanly) prior to `OpenRCX` `.spef` extraction, `write_db`, and `write_def`, ensuring `100 %` bit-synchronous `ODB/DEF/SPEF/GDSII` archives.
5. **Permanent IHP SG13G2 PDK & Merger Fixes:**
   * **`sg13g2_decap_8` Width Anomaly (`7` Sites = `3.36 µm` vs. `fill_8` = `3.84 µm`):** `v6_swap_m1_crossed_decaps` in `rtl_v6/scripts/openroad_v6_inc_finalizer.tcl` splits `sg13g2_decap_8` into `sg13g2_fill_4` (`1.92 µm`) + `sg13g2_fill_2` (`0.96 µm`) + `sg13g2_fill_1` (`0.48 µm`) = `3.36 µm` exact (`CHIPWIDE_LEF_OVERLAPS = 0`, `FEOL DRC = 0`).
   * **2D/L Minkowski `M3.d` & `NW.d` Closure (`rtl_v6/scripts/v6_def2gds_merge.py`):** `_fallback_minkowski_pocket` closes stacked-via `Metal2..Metal4` pads to `Area >= 0.145 µm² > 0.144 µm²` while enforcing `width_check(200)` (`Mn.a >= 0.20 µm`) and Euclidean `space_check(210)` / `separation_check(210)` (`Mn.b >= 0.21 µm`), achieving **`unpatched = 0`** across all `11,485` `Metal3` small pads.
   * **Netgen `1.5.272` Port-Alias Fix:** `v6_macro_signoff_helpers.py` handles `"|"` disconnected-internal-alias tokens cleanly (`Circuits match uniquely`).
6. **Mandatory Flattened `±15 µm` KLayout Clip Precheck (`~1.5 min` vs. `40 min`):** Before launching any `40 min` full-chip `16T` KLayout DRC, all edited regions are clipped at `±15.0 µm`, flattened to true top-cell coordinates (`ccell.flatten(True)`), and checked with `run_drc.py --run_mode flat --mp 16 --no_density` over the `±11.0 µm` (`22 × 22 µm`) interior. Full-chip signoff launches **only** when `unpatched == 0` and **`all windows == 0` hits**.
7. **Deterministic Reproduction & Falsification Protocol:**
   ```bash
   # 1. Verify frozen Gold-Archive SHA-256 integrity (47/47 files):
   (cd /home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_quadruple_zero_20261207 && sha256sum -c SHA256SUMS.txt)
   # 2. Re-run Zero-Default Macro Signoff Auditor v2 (must exit rc=0, all_passed=True, torch_imported=False):
   /home/nathalia/vmax_310/bin/python3 tools/v6_jedi_macro_audit.py \
     --macro-dir rtl_v6/macros --build-dir /tmp/sync37r_build --log-prefix /tmp/sync37r
   # 3. Re-run 0-Token Telemetry Sentinel Dry-Run Acceptance Tests A/B/C & 204-Test Regression:
   /home/nathalia/chip_v6.sh sentinel --self-test
   /home/nathalia/vmax_310/bin/python3 -m unittest discover -s vmax_alpha/tests -p 'test_*.py' -v
   ```
   *Falsification Criteria:* Any single non-zero checksum in `SHA256SUMS.txt`, `rc != 0` in `v6_jedi_macro_audit.py` v2, any violation in unmodified `IHP SG13G2` `run_drc.py --run_mode deep --mp 16 --no_density --antenna`, any `Netgen 1.5.272` mismatch, negative slack in `TYP`/`FAST`/`SLOW` `OpenSTA`, any function in `telemetry_sentinel.py` exceeding `McCabe CC = 5`, or failure of Sentinel Tests `A`/`B`/`C` immediately falsifies the corresponding gate.
