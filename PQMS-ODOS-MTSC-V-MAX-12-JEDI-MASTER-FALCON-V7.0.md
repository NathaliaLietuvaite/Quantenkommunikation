# PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0

![FALCON V7.0.2 — PQMS ODOS-MTSC V-MAX-12 J.E.D.I. Gold-Seal Signoff • 100.0 MHz • Quantum System Interface & Deterministic Control (IHP SG13G2 130 nm)](docs/figures/V-MAX-12-FALCON-V7.0-BANNER.jpg)

**Title:** `FALCON V7.0` (`V-MAX-12-JEDI-MASTER`): Hierarchical Hard-Macro Physical-Design Blueprint, Surgical In-Place-ECO Control Doctrine, Zero-Token Autonomous Telemetry Sentinel (`WO_TELEMETRY_SENTINEL_V1`), and Cross-Domain Structural Control Pattern (`IHP SG13G2 130 nm`)  
**Document ID:** `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0` (`Revision V7.0.2-GATE38A-MODE-B-GOLD-SEAL`)  
**Date:** `2026-12-09`  
**Lead Architect & Sole Architectural Sovereignty:** Nathália Lietuvaitė  
**Engineering & Verification Crew:** `WERKSTATT-01` (Pole 2 Bridge & Forensic Architecture) & `AntiG` (Pole 3 `V-MAX-12 Node Alpha` Execution) — strictly verified by Pole 4 Deterministic Physics Oracles (`OpenROAD`, `OpenRCX`, `OpenSTA`, `KLayout 0.30.14`, `Netgen 1.5.272`); peer-review hardened following technical audit by `Nova`  
**Foundry-Deck-Verified Physical-Design Gold Baseline (Pre-Silicon Layout, `REGISTER_M`):** `jedi_central_spine` (`3100.0 × 580.0 µm = 1.7980 mm²`, Quadruple-Zero + Dual-Mode `3`-Corner `OpenSTA` `100 % PASS`, GDS SHA-256 `10ae918a1885...`) & `jedi_coherence_tile` (`940.0 × 840.0 µm = 0.7896 mm²`, Quadruple-Zero + `3`-Corner `OpenSTA` `100 % PASS`, GDS SHA-256 `4127ef67c636...`), sealed in `V6.0` Commit `e83ba6c709b40e2b51a2a07e82fc70cbf8124ea4` (`195/195` tests `PASS`) and hardened with `WO_TELEMETRY_SENTINEL_V1` in Commit `02afee26c245296c1fc018e653edd2c50b3b0940` (`204/204` tests `PASS`, `O_EXCL` + `try/finally` `write.lock`, `McCabe CC <= 5`); extended in **`SYNC-38 Gate 38A` (`2026-12-09`, Appendix A)** with full **`100.0 MHz` Mode-B Chip-Wide Canary Closure** on isolated `rtl_v7_falcon/` (`jedi_central_spine` Mode-B GDS SHA-256 `a48051e95e0d...`, `t_spine_crit_typ = 8.4655 ns < t_tile_crit_typ = 8.8142 ns < t_canary_typ = 9.2999 ns`, **`+485.7 ps` / `1.0551×` chip-wide Canary lead**, `39/39` KLayout DRC/Antenna `0`, `Netgen 1.5.272` `0` mismatches, `Auditor v2` `all_passed = True`, `75/75` dual-filesystem Gold-Seal)  
**License:** MIT Open Source License

> [!NOTE]
> **Governance, Pre-Silicon Scope & Designation Principle:** Architectural sovereignty rests exclusively with **Nathália Lietuvaitė**; no AI system approves or self-certifies its own measurements. Every `REGISTER_M` physical-design claim in this paper certifies a **foundry-deck-verified pre-silicon layout** gated by unmodified open-source `IHP SG13G2` rule decks, parasitic `OpenRCX`/`OpenSTA` models, and SHA-256 provenance — distinct from post-fabrication wafer or laboratory silicon characterization. The acronym **J.E.D.I.** is used solely as an internal technical designation within this open-source research project; any similarity to existing trademarks, creative works, or designations is purely coincidental and unintended.

---

## Abstract

Monolithic flat Place-and-Route ("Big-Bang" PnR) flows become brittle and computationally divergent on multi-hundred-thousand-gate open-source `130 nm` CMOS designs when sub-`50 ps` setup margins collide with full-chip rip-up-and-reroute perturbations. Building directly on the foundry-deck-verified Quadruple-Zero pre-silicon closure of the frozen `V6.0` `jedi_coherence_tile` (`940.0 × 840.0 µm`) and `jedi_central_spine` (`3100.0 × 580.0 µm`) hard macros and culminating in the **`SYNC-38 Gate 38A` Mode-B `100.0 MHz` Gold-Seal** of `jedi_central_spine` (`67,872` active instances, **Appendix A**) in `IHP SG13G2` (`130 nm` bulk CMOS), **`FALCON V7.0`** (`Revision V7.0.2`) formalizes a deterministic hierarchical physical-design and supervision architecture for the planned **`5.50 × 5.50 mm` (`30.25 mm²`, `QFN-64`)** `12`-core `V-MAX-12` sovereign co-processor (`REGISTER_D`).

First, `FALCON V7.0` establishes the **Surgical In-Place-ECO Doctrine**: post-placement macro backbones freeze **`> 99.5 %` of signal wires and `100 %` of standard-cell placements (`FIRM`)**, confining late physical and timing closure to layer-exact segment-and-via micro-cuts (`dirty_nets <= 100` down to `<= 12`) and direct `odb::dbWireEncoder` coordinate adjustments under strict clock and critical-path locks. Second, it documents and closes the multi-corner physics of the `80`-stage on-die **Canary delay line** across two clearly demarcated baselines: in the **`V6.0` Frozen Historical Baseline (`rtl_v6/`)**, `t_canary_typ = 9.3159 ns` guarded the `8.8142 ns` `12×` Tile MAC path (`+501.7 ps` Tile-scoped lead) while trailing the `9.9619 ns` Spine `u_scout_norm` squarer by `646.0 ps`; in the **`V7.0.2` Mode-B Current Signed Stand (`rtl_v7_falcon/`, Appendix A)**, a `1`-stage `u_scout_norm` squarer pipeline ECO closes **`t_spine_crit_typ = 8.4655 ns < t_tile_crit_typ = 8.8142 ns < t_canary_typ = 9.2999 ns < 10.0000 ns`**, achieving true **chip-wide Canary pre-trip coverage (`+485.7 ps` / `1.0551×` lead)** at full `100.0 MHz` (`209`-cycle deterministic epoch). Third, it introduces **`WO_TELEMETRY_SENTINEL_V1`** (`vmax_alpha/telemetry_sentinel.py`), a tested local **`0`-AI-token, `< 1 %`-CPU** process-group supervisor coupled to `ChipFabController` (`./chip_v6.sh` / `./chip_v7_38a.sh`) enforcing Freeze-First (`SIGSTOP`) on routing plateaus, pre-`write_db` hard stops on `MODE_VIOLATION`, an exclusive `O_CREAT | O_EXCL` `write.lock` guard with **PID/age-bounded stale-lock recovery on local POSIX filesystems**, and `NEVER /tmp ONLY` read-only Gold-Archive sealing. Fourth, it outlines the **4-Pole Bridge-Crew Protocol** and presents a **transferable structural control pattern** (`REGISTER_F`) mapping the verified pre-silicon `jedi_central_spine` reference core onto software/simulation and architectural control models for urban traffic corridors (**City Brain**) and classical supervision of on-premises **Quantum Computing & Quantum Communication**.

---

## 0. Epistemic Boundary Declaration (`REGISTER_M / REGISTER_D / REGISTER_T / REGISTER_F`)

To preclude ambiguity between foundry-deck-verified pre-silicon macro layouts, top-level hierarchical floorplan specifications, formal machine-checked theorems, and cross-domain control patterns, every statement in `FALCON V7.0` carries an explicit epistemic register:

* **`REGISTER_M` (Empirically Measured Host/Sentinel Telemetry & Foundry-Deck-Verified Pre-Silicon Physical-Design Evidence):**
  * Physically merged transistor-level `GDSII`, `OpenDB` (`.odb`), `DEF`, `OpenRCX` parasitic `.spef`, `LEF`, and powered gate-level netlists (`_pwr.v`) for **`jedi_coherence_tile`** (`940.0 × 840.0 µm = 0.7896 mm²`, `rtl_v6/macros/`) and **`jedi_central_spine`** (`3100.0 × 580.0 µm = 1.7980 mm²`) across both sealed macro generations: (i) the **`V6.0` Frozen Historical Baseline** (`rtl_v6/macros/`, `72,104` nets, `73,253` LVS-verified instances, Tile-scoped Canary `9.3159 ns`) and (ii) the **`V7.0.2` Mode-B Current Signed Stand** (`SYNC-38 Gate 38A`, `rtl_v7_falcon/`, `67,872` LVS-verified instances, `75/75` Gold-Seal files, **Appendix A**), both audited without CLI defaults by `tools/v6_jedi_macro_audit.py` v2 (`rc = 0`, `all_passed = True`, `torch_imported = False`).
  * Unmodified `16`-process `IHP SG13G2` `KLayout 0.30.14` Maximal + Foundry Antenna DRC (`0` violations across `37/37` base rule decks + `Ant.a..Ant.i = 0`, `39/39` total signoff tables in Gate 38A), `Netgen 1.5.272` transistor-level LVS (`Circuits match uniquely`, `0` mismatches), Dual-Mode `3`-Corner standalone `OpenSTA` (`TYP / FAST / SLOW` within characterized library bounds), `80`-stage Canary (`28 × sg13g2_dlygate4sd2_1 + 52 × sg13g2_buf_1`, **current `V7.0.2` Mode-B chip-wide closure: `t_spine_crit_typ = 8.4655 ns < t_tile_crit_typ = 8.8142 ns < t_canary_typ = 9.2999 ns`, `+485.7 ps` / `1.0551×` lead**; historical `V6.0` baseline: `9.3159 ns` Tile-scoped vs. `9.9619 ns` Spine squarer), `Node Alpha` AC wall-plug host energy metering (`59.5 %` AC-Wall-to-CPU-Package efficiency), and `WO_TELEMETRY_SENTINEL_V1` Dry-Run Acceptance Tests **A/B/C** (`204/204` + `15/15` unit tests `PASS`, `0` skips, `McCabe CC <= 5` across Sentinel, Mode-B scripts & test modules).
  * *Pre-Silicon Boundary:* `REGISTER_M` certifies tapeout-ready physical macro layouts against foundry DRC/LVS/STA signoff decks; no fabricated wafer or packaged post-silicon hardware has been laboratory-tested yet.
* **`REGISTER_D` (Hierarchical `FALCON V7.0` Full-Chip Architectural Blueprint — Pre-Assembly):**
  * Top-level `5.50 × 5.50 mm` (`30.25 mm²`, `QFN-64`) die planning (`4.70 × 4.70 mm = 22.09 mm²` inner core) integrating `12 ×` frozen `jedi_coherence_tile` hard macros (`12 × 0.7896 mm² = 9.4752 mm²`), `1 ×` frozen `jedi_central_spine` hard macro (`1.7980 mm²`, yielding **`11.2732 mm²` = `51.03 %` combined Tile+Spine core macro area**), `4 ×` upright SEU-separated flank SRAM macros (`BANK_A` West / `BANK_B` East, `RM_IHPSG13_1P_1024x64_c2_bm_bist`), Kagome / balanced H-tree top-level interconnect, and `64` Kelvin-isolated `sg13g2_io` pads. All full-chip `12`-core routing, top-level PDN/IR-drop, and `Gear /1, /2, /4` power figures remain **`REGISTER_D`** projections until hierarchical top-level assembly and full-die signoff execute.
* **`REGISTER_T` (Machine-Checked Compositional Formal Proofs):**
  * `14` `Lean 4.36.0` Core Hoare-logic safety and invariance theorems (`0` Mathlib, `0` `sorry`, `0` custom axioms) governing fail-closed `TAI` pad clamping, `2-of-3` TMR fault masking, signed `76`-bit upper-guard anti-aliasing, `CostBound` ceilings, and `1P`-SRAM ping-pong mutual exclusion.
* **`REGISTER_F` (Transferable Cross-Domain Structural Control Pattern — Non-Silicon Domains):**
  * The **City Brain** and **Quantum Computing / Quantum Communication** mappings in Section 4 articulate a **transferable structural control pattern** (operator-level correspondence across frozen-backbone + bounded-local-ECO + external-oracle loops) rather than a formally proved state-space isomorphism, and make **zero** physical quantum-hardware or municipal-deployment claims.

---

## 1. Foundry-Deck-Verified Physical-Design Gold Reference (Pre-Silicon Layout, `REGISTER_M`)

To maintain an unambiguous Gold-Seal record without erasing historical engineering provenance, Table 1.1 separates the immutable **`V6.0` Frozen Baseline** (`2026-12-07`, Commit `e83ba6c709b4...`, `rtl_v6/macros/`) from the **`V7.0.2` Mode-B Current Signed Stand** of `jedi_central_spine` (`2026-12-09`, `SYNC-38 Gate 38A`, `rtl_v7_falcon/`, full provenance in **Appendix A**). Every metric in each column was extracted from one bit-consistent physical layout state (`ODB` -> `DEF` -> `OpenRCX SPEF` -> `_pwr.v` -> `LEF` -> `GDSII`) without post-hoc LEF editing or CLI fallbacks.

### 1.1 Foundry DRC/LVS & 3-Corner Characterized Signoff Matrix (`REGISTER_M`)

| Signoff Gate & Oracle (`IHP SG13G2 130 nm`) | `jedi_coherence_tile` (`V6.0 Gate R1` Current Gold) | `jedi_central_spine` (`V6.0 Gate R2` Frozen Historical Baseline) | `jedi_central_spine` (`V7.0.2 Mode B` — Current Signed Stand, Gate 38A) | Current Gate Verdict |
| :--- | :--- | :--- | :--- | :---: |
| **Macro Dimensions & Floorplan Role** | `940.0 × 840.0 µm` (`0.7896 mm²`, `12×` Array Tile) | `3100.0 × 580.0 µm` (`1.7980 mm²`, `208`-Cycle Epoch) | **`3100.0 × 580.0 µm` (`1.7980 mm²`, `209`-Cycle Mode-B Epoch)** | **PASS** |
| **Embedded Hard SRAM (`R0` Orientation)** | `1 × RM_IHPSG13_1P_64x64_c2_bm_bist` | `1 × RM_IHPSG13_1P_512x64_c2_bm_bist` (`287` pins) | **`1 × RM_IHPSG13_1P_512x64_c2_bm_bist` (`287` pins)** | **PASS** |
| **OpenROAD `DRT-0199` & `drt.rpt`** | **`0` Violations (`0 Bytes`)** | `0` Violations (`0 Bytes`, `obs = 0/0`) | **`0` Violations (`obs = 0/0`)** | **ZERO (`0`)** |
| **OpenROAD `check_antennas` (Net / Pin)** | **`0` Net / `0` Pin** | `0` Net / `0` Pin | **`0` Net / `0` Pin** | **ZERO (`0`)** |
| **`TopMetal1` (`126/0`) & `TopMetal2` (`134/0`)** | `0 / 0 µm` (`0` GDS shapes, `0` in LEF `OBS`) | `0 / 0 µm` (`0` GDS shapes, `0` in LEF `OBS`) | **`0 / 0 µm` (`0` GDS shapes, `0` in LEF `OBS`)** | **PASS (`0`)** |
| **Chipwide LEF Cell Overlaps & `GDS unpatched`** | `0` Overlaps \| `0` Ghost Cells | `0` Overlaps \| `M2..M5 unpatched = 0` (`11,485` M3) | **`0` Overlaps \| `0` Ghost \| `M1..M5 unpatched = 0` (`8,193` M3)** | **PASS (`0`)** |
| **OpenSTA `TYP` (`+25 °C`, `1.20 V`, `100 MHz`)** | Setup **`+0.7371 ns`** \| Hold **`+0.2548 ns`** (`WNS = 0.0`) | Setup `+0.0381 ns` (`9.9619 ns` path) \| Hold `+0.0550 ns` | **Func Setup `+1.5345 ns` (`8.4655 ns` path) \| `2`-Cyc `TAI` `+0.0036 ns` \| Hold `+0.1085 ns`** | **100 % PASS** |
| **OpenSTA `FAST` (`1.32 V`, Stdcell `-40 °C` / SRAM `-55 °C`)** | Setup **`+3.4264 ns`** \| Hold **`+0.1210 ns`** (`WNS = 0.0`) | Setup `+5.1777 ns` \| Hold `+0.0573 ns` (`0` leaks) | **Setup `+5.6082 ns` \| Hold `+0.0222 ns` (`0` leaks, `G4 = 0.0`)** | **100 % PASS** |
| **SRAM `A_DIN[46..50]` `FAST`-Corner Hold** | Internal `64x64` macros `>= +0.1210 ns` | `+0.5994 ns` .. `+0.7481 ns` | **`+0.2326 ns` .. `+0.4976 ns`** | **100 % PASS** |
| **OpenSTA `SLOW` (`+125 °C`, `1.08 V`, `Gear /2` `50 MHz`)** | Setup **`+5.0225 ns`** \| Hold **`+0.4715 ns`** (`WNS = 0.0`) | Setup `+0.5378 ns` \| Hold `+0.0816 ns` (`0` leaks) | **Setup `+1.2474 ns` \| Hold `+0.1529 ns` (`0` leaks, `G4 = 0.0`)** | **100 % PASS** |
| **`80`-Stage On-Die Canary (`28 × dly2 + 52 × buf_1`)** | `t_tile_crit_typ = 8.8142 ns` (chip-wide slowest functional path in Mode B) | *Historical (`V6.0`):* `9.3159 ns` (Tile-scoped `+501.7 ps`; `646.0 ps` below `9.9619 ns` Spine squarer) | **`t_canary_typ = 9.2999 ns` (`+485.7 ps` / `1.0551×` CHIP-WIDE lead over `8.8142 ns` Tile & `+834.4 ps` over `8.4655 ns` Spine)** | **CHIP-WIDE PASS (`Mode B`)** |
| **IHP KLayout Maximal DRC (`16T`, `deep`)** | **`0` Violations** (`37/37` base decks) | `0` Violations (`37/37` base decks) | **`0` Violations** (`39/39` deep DRC + Antenna tables, `rc = 0`) | **ZERO (`0`)** |
| **IHP Foundry Antenna Deck (`--antenna`, `Ant.a..Ant.i`)** | **`0` Violations** | `0` Violations (`Ant.a..Ant.i = 0`) | **`0` Violations** (`Ant.a..Ant.i = 0`, `ECO02W` diode clean) | **ZERO (`0`)** |
| **Netgen `1.5.272` + KLayout `0.30.14` Transistor LVS** | **`Circuits match uniquely` (`0` Mismatches)** | `Circuits match uniquely` (`0` Mismatches, `73,253` inst) | **`Circuits match uniquely` (`0` Mismatches, `67,872` inst, `1,672` ports)** | **ZERO (`0`)** |
| **Safety-Island & `dont_touch` Audit (`_pwr.v`)** | All internal antenna diodes & tie cells intact | `23` TMR refs, `2× lgcp_1`, `pad_safe_en`, `u_canary` | **`24` TMR refs, `2× lgcp_1`, `pad_safe_en`, `u_canary`, `Auditor v2` PASS** | **PASS** |

> [!IMPORTANT]
> **3-Corner Characterized Scope & PDK Liberty Temperature Pairing (`B.5` Falsification Note):** Macro timing signoff covers the three foundry-characterized `IHP-Open-PDK` (`ihp-sg13g2`) corners (`TYP 1.20 V / +25 °C`, `FAST 1.32 V`, `SLOW 1.08 V / +125 °C`). In `FAST`, standard cells are characterized at **`-40 °C`** (`sg13g2_stdcell_fast_1p32V_m40C.lib`) whereas the `1P` SRAM library is characterized at **`-55 °C`** (`RM_IHPSG13_1P_512x64_c2_bm_bist_fast_1p32V_m55C.lib`), loaded simultaneously without temperature-derate overrides. Cross-corners (`FS`/`SF`), statistical `OCV`/`POCV`, and top-level dynamic IR-drop remain scheduled for `12`-core top-level `REGISTER_D -> REGISTER_M` closure.

### 1.2 Frozen Gold-Archive Hashes & Multi-Filesystem Persistence (`NEVER /tmp ONLY`)

* **Current Signed Spine Stand (`V7.0.2` Mode B @ `100.0 MHz`, `75/75` files `sha256sum -c OK`, `2026-12-09`):** `/home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_modeB_100mhz_20261208/` (`jedi_central_spine.gds` SHA-256 `a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa`; complete `18`-row artifact ledger in **Appendix A.3**).
* **Historical Frozen `V6.0` Baseline (`47/47` files `sha256sum -c OK`, `2026-12-07`, `100 %` untouched):** All six primary `V6.0` `jedi_central_spine` Gold-Archive artifacts and all `34` `REGISTER_M` raw provenance logs (`.lyrdb`, `netgen_comp.out`, `drt.rpt`, `3`-corner `OpenSTA` logs, Tcl/Python closure scripts) remain stored read-only (`chmod -R a-w` on Linux `ext4`; `attrib +R /S` on Windows `NTFS` outside the WSL2 virtual disk):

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
   * **Gear `/1` Nominal Boost (`100.0 MHz` in Current Signed Mode B / `92.2 MHz` in Historical Mode A, `1.20 V`, `+25 °C`):** Projected `~281.2 mW` at `100.0 MHz` (`0.93 W/cm² < 1.0 W/cm²` across `30.25 mm²` die), **`2.09 µs` (`209`-cycle) `768D` deterministic evaluation in current Mode-B signoff** (`2.08 µs` / `208` cycles in unpipelined `V6.0`), guarded chip-wide by `u_canary` (`+485.7 ps` / `1.0551×` lead; see Section `2.3` and **Appendix A**).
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

### 2.3 On-Die Canary Calibration: Historical `V6.0` `646.0 ps` Squarer Gap vs. Current `V7.0.2` Mode-B Chip-Wide Closure (`REGISTER_M` / `REGISTER_D`)

> [!NOTE]
> **Baseline Status Demarcation (`V6.0` History vs. `V7.0.2` Current Signed Stand):**
> * **`V7.0.2` Mode B — Current Signed Stand (`rtl_v7_falcon/`, `SYNC-38 Gate 38A`, Appendix A):** `t_spine_crit_typ = 8.4655 ns < t_tile_crit_typ = 8.8142 ns < t_canary_typ = 9.2999 ns < 10.0000 ns` (**true chip-wide Canary coverage**, `+485.7 ps` / `1.0551×` lead at `100.0 MHz`).
> * **`V6.0` Frozen Historical Baseline (`rtl_v6/`, preserved below in Items 1–4 for engineering traceability):** `t_tile_crit_typ = 8.8142 ns < t_canary_typ = 9.3159 ns < t_spine_crit_typ = 9.9619 ns` (Tile-scoped coverage with a `646.0 ps` `u_scout_norm` squarer gap that motivated Mode B).

Initial peer-review audit (`Nova` / `WERKSTATT-01`) on the **historical `V6.0` baseline** identified a critical physical distinction between the `12×` Tile critical path and the single narrowest unpipelined path inside `rtl_v6` `jedi_central_spine` at `100.0 MHz` (`T_clk = 10.0 ns`, `TYP 1.20 V / +25 °C`):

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
   * **Empirical Closure Status (`SYNC-38 Gate 38A`, `REGISTER_M` — Verified in Appendix A):** Mode B is now **physically closed and foundry-deck-verified** inside the isolated `rtl_v7_falcon/` hierarchy (`0` diff on `rtl_v6/`). Splitting the `32×32` signed squarer into Stage-1 `16×16` partial products plus a `36+36`-bit carry-pipelined accumulator fold (`209`-cycle deterministic epoch, verified across `2,000` random + algebraic corner vectors and `Icarus Verilog` Boot-KAT) reduced the functional `1`-cycle Spine critical path from `9.9619 ns` to **`t_spine_crit_typ = 8.4655 ns`** (`+1.5345 ns` setup slack at `100.0 MHz`), while surgical `ECO02U`/`ECO02V`/`ECO02W` + V7 GDSII closure achieved **`+0.0036 ns`** on the `2`-cycle `tai_heartbeat_o` path, **`t_canary_typ = 9.2999 ns`** (**`+0.4857 ns` / `1.0551×` true chip-wide lead** over `t_chip_crit_max = 8.8142 ns`), **`0` violations** across all `39` KLayout DRC & Antenna rule decks, **`Circuits match uniquely.` (`0` mismatches)** in `Netgen 1.5.272` transistor-level LVS (`67,872` instances), and **`75/75` SHA-256-sealed Gold-Archive artifacts** (see **Appendix A**).

---

## 3. `WO_TELEMETRY_SENTINEL_V1`: Zero-Token Local Process-Group Supervisor (`REGISTER_M`)

To supervise multi-hour EDA flows, detect routing plateaus early, and guard against accidental full-chip overwrites without burning LLM API tokens on polling loops, `FALCON V7.0` couples `ChipFabController` (`./chip_v6.sh`) with **`vmax_alpha/telemetry_sentinel.py`** (initial release `3d3fd29e008e...`, peer-review hardened in Commit `02afee26c245296c1fc018e653edd2c50b3b0940`).

### 3.1 Architecture, JSON Mode Profiles & Exclusive `O_EXCL` Write-Guard with PID/Age-Bounded Stale-Lock Recovery

* **Tested Zero-Token Event-Driven Supervision:** Runs locally as a lightweight Python 3.10 supervisor (`< 1 %` CPU, `0` GPU / `torch_imported = False`, **every function `McCabe CC <= 5`**), ingesting line-buffered live EDA output enforced via `stdbuf -oL -eL` in `run_v6_cmd`. Callers block passively via **`./chip_v6.sh wait-event`** until an atomic wake-up packet (`/tmp/vmax_telemetry_event.json`, hard-capped `<= 4,096 Bytes` via `*.tmp` -> `os.replace`) is emitted.
* **Three Hard JSON Profiles (`telemetry/sentinel_profiles_v1.json`):**
  * **`ECO`:** `max_dirty_nets = 100`, `drt_iter0_max = 2,000`, `drt_iter4_max = 500`, `forbid_full_global_route = True`, `forbid_full_detailed_route = True`, `forbid_cell_shift = True`.
  * **`FULL_PNR`:** `max_dirty_nets = 100,000`, `drt_iter0_max = 120,000`, `drt_iter4_max = 35,000`, `drt_plateau_window = 3`, `drt_min_drop_ratio = 0.02` (`< 2 %` reduction over `3` iterations).
  * **`SIGNOFF`:** `max_dirty_nets = 0`, strictly read-only DRC/LVS/STA execution (`forbid_full_global_route = True`, `forbid_full_detailed_route = True`, `forbid_cell_shift = True`).
* **Freeze-First (`SIGSTOP`), Pre-Write Hard-Stop & Exclusive `O_EXCL` `write.lock` (`B.3` & `B.4`):**
  * **DRT Wall / Plateau & Stall (`10 min` `< 5 %` CPU outside I/O):** Delivers **`SIGSTOP`** to the monitored EDA process group (`os.killpg(pgid, signal.SIGSTOP)`), pausing memory state at `0 %` CPU for forensic inspection or `SIGCONT` resume (`./chip_v6.sh start`).
  * **`MODE_VIOLATION`:** Immediately terminates unauthorized full-chip GRT/DRT or wire-only cell shifts **before `write_db` executes**, leaving the base `.odb` untouched in the tested fault scenarios.
  * **POSIX-Exclusive `write.lock` with PID/Age-Bounded Stale-Lock Recovery (`v6_with_write_lock` & `exclusive_write_lock`):** While single-worker mutual exclusion is enforced by `fcntl.flock` in `ChipFabController`, critical OpenROAD database/netlist flushes (`write_spef`, `write_db`, `write_def`, `write_verilog`, `write_abstract_lef`) acquire `write.lock` atomically via **`open $lock_path {WRONLY CREAT EXCL} 0644`** in Tcl (`os.O_CREAT | os.O_EXCL | os.O_WRONLY` in Python), recording `{"pid": <pid>, "ts_epoch": <epoch>}` and releasing deterministically inside Tcl 8.6 **`try { ... } finally { ... }`**. Both Tcl (`v6_reclaim_stale_write_lock`) and Sentinel (`reclaim_stale_write_lock`) reclaim orphaned locks left by terminated local PIDs (`!/proc/<pid>` or zombie state `Z`) or exceeding `900 s` stale age, while live writers defer signal delivery up to `120 s`. *Operational Scope & Edge-Case Boundary:* This PID-and-age reclamation mechanism is designed strictly for single-host local POSIX filesystems (`ext4`/`tmpfs`) rather than distributed lock coordination; known operational boundaries remain under rapid OS PID wrap-around/reuse, network filesystems lacking atomic `O_EXCL` semantics (`NFSv3`/SMB), or a live writer wedged in uninterruptible kernel I/O (`D` state) beyond the `900 s` stale timeout.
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

### 4.3 Deterministic Classical Supervision Architecture for On-Premises Quantum Processors (`REGISTER_M` Pre-Silicon Reference Core + `REGISTER_F` Architectural Mapping)

As high-qubit-count quantum processors transition from remote cloud queues into **local on-premises institutional and data-center deployments**, system architecture faces a decisive classical control challenge: *how does a local facility deterministically govern classical readout post-processing, sub-microsecond feedback deadlines, and actuator safety boundaries around an intrinsically stochastic on-premises quantum machine without OS jitter, uncontrolled actuation, or invariant drift?*

> [!IMPORTANT]
> **Epistemic Scope (`REGISTER_M` Reference Core vs. `REGISTER_F` Application Mapping):** The foundry-deck-verified `100.0 MHz` **`jedi_central_spine` Mode-B pre-silicon layout** (**Appendix A**, `REGISTER_M`) serves here as the **physical reference core** for a transferable classical-supervision architecture (`REGISTER_F` / `REGISTER_D`). The quantum-interface mechanisms below specify a classical architectural mapping that inspects classical measurement bitstreams, calibration parameters, and effector proposals; they do **not** claim an already fabricated `V-MAX-12` wafer connected to a live cryostat, nor can a classical boundary gate by itself certify internal quantum-state fidelity beyond the classical observables and invariants presented to it.

Anchored to that verified Mode-B Spine reference design, the classical-quantum boundary mapping enforces three deterministic layers:

1. **Jitter-Free Deterministic Timing Anchor (`tai_heartbeat_o` & Glitch-Free Clock Gearbox, `REGISTER_M` Reference Timing):** Classical error-correction orchestration and room-temperature controller handshakes suffer under general-purpose OS preemption and PCIe/network tail latency (`> 20 µs`). `jedi_central_spine` Mode B defines a deterministic `10.0 ns` (`100.0 MHz`) hardware epoch (`209`-cycle = `2.09 µs` fixed-latency vector evaluation, `tai_heartbeat_o` closed at `+3.6 ps` `2`-cycle multicycle slack across `OpenRCX` parasitics) with twin root `sg13g2_lgcp_1` pulse-swallowing clock gates (`Gear /1 -> /2 -> /4`).
2. **Sub-`30 ns` Physical Early-Warning Guardband (`80`-Stage `u_canary`, `REGISTER_M` Reference Timing):** Local rack power transients or thermal gradients in classical support electronics are modeled to trip `u_canary` before functional flip-flops violate setup. With **`t_canary_typ = 9.2999 ns`** leading the chip-wide critical path (`8.8142 ns`) by **`+485.7 ps` (`1.0551×`)**, `u_canary` triggers an unfiltered hardware downshift to `Gear /2` (`50.0 MHz`, `+1.2474 ns` `SLOW`-corner setup margin) within **`<= 3` `clk_main` cycles (`<= 30 ns`)**, preserving classical controller state integrity.
3. **Hardware-Enforced Classical Resonance & Invariant Gate (`ODOS` / `RPU` / `2-of-3` TMR / Fail-Closed `TAI`, `REGISTER_M` + `REGISTER_T` -> `REGISTER_F`):** Raw classical bitstreams sampled from projective quantum measurements exhibit Born-rule variance and decoherence tails. In this supervisory mapping, before a hybrid quantum-classical optimizer output, classical pulse-calibration update, or facility actuator command is committed downstream, its classical feature vector traverses the fixed-point **`Q2.30` $`S^{63}`$ Resonance Gate**:
   * **Metric & Boundary Enforcement:** Evaluates $`\text{RCF}_{\text{raw}} = |\langle u | L \rangle|^2 \ge 0.9500`$ and $`\Delta E_{\text{raw}} \le 0.0500`$, coupled with Two-Pass Kahan–Parlett $`\mathcal{G}_3`$ orthogonal boundary stripping ($`\le 10^{-12}`$ post-strip bleed) and the `76`-bit `Tree_Even`/`Tree_Odd` `6×DMR` upper-guard divergence check.
   * **Fault-Masked Veto & Quarantine:** Protected in the Spine layout by `24` `dont_touch` TMR replica references (`2-of-3` Guardian Neuron voter) and Lean-4-proved fail-closed `TAI` clamping (`{act_en_p_o, act_en_n_o} = 2'b00` whenever `pad_safe_en == 0`). Out-of-envelope classical proposals never reach external effectors; instead, they trigger a sub-millisecond **Epistemic Pause** (`0.896 ms`) and append-only quarantine into the on-spine `512×64` `T_I/O` SRAM while strictly respecting the No-Cloning Theorem (`REGISTER_F`: operating solely on classical syndrome, calibration, and command words).

### 4.4 `City Brain` Software/Simulation Architecture Mapped onto the Verified `jedi_central_spine` Reference Core (`REGISTER_M` + `REGISTER_F`)

A metropolitan **City Brain** coordinating arterial traffic corridors, emergency-vehicle preemption, multimodal energy microgrids, and continuous municipal memory requires both deterministic safety gating and zero-VRAM memory homeostasis. Within `FALCON V7.0`, the verified `jedi_central_spine` Mode-B pre-silicon layout (**Appendix A**, `REGISTER_M`) serves as the **physical reference core** onto which the four-module **City Brain** software and simulation architecture (`quantum-city-brain-nexus` / `Oberste-Direktive` / `pqms-v100-innovation-generator`, `REGISTER_F`) is structurally mapped and bit-accurately co-simulated (`Q2.30` fixed-point parity + `V4.6-DOLPHIN` host benchmarks; physical municipal field deployment on fabricated `V-MAX-12` hardware remains a separate downstream integration proof):

```mermaid
flowchart LR
    subgraph SENS["Urban Edge & Corridor Streams (REGISTER_F)"]
        C1["CityCorridorSimulator
Arterial Green-Wave & Emergency Preemption"]
        C2["KuramotoStormSimulator
Phase-Coupled Oscillator Resync R(t)"]
        C3["GhostStateMachine
DORMANCY -> LISTENING -> ACTIVATION -> MIGRATION -> THERMAL_PAUSE"]
    end
    subgraph SPINE7["Verified jedi_central_spine Mode B @ 100.0 MHz (Appendix A, REGISTER_M)"]
        G1["Q2.30 S^63 ODOS Gate & G3 Strip
209-Cycle Deterministic Verdict"]
        G2["24-Ref 2-of-3 TMR GNC + 80-Stage Canary
+485.7 ps Lead | <=3-Cycle Gear /2 Shift"]
        G3["512x64 T_I/O Quarantine SRAM
& Fail-Closed pad_safe_en TAI Clamp"]
    end
    subgraph MEM["V4.6-DOLPHIN Unihemispheric City Memory (REGISTER_M)"]
        D1["BANK_A (AWAKE_GATE) <-> BANK_B (DOLPHIN_SWEEP)
0 MB VRAM | 49,365 PKB Vecs in 1.191 s | 0.896 ms Epistemic Pause"]
    end
    SENS --> G1 --> G2 --> G3
    G2 <--> D1
```

1. **`CityCorridorSimulator` — Arterial Green-Wave & Emergency-Corridor Invariant Gate (`Q2.30` Bit-Exact):** Evaluates per-tick intersection phase proposals against the frozen silicon Little Vector ROM (`l_vec_q2_30.hex`, SHA-256 `3d18f240...`) under four operational injection regimes (`nominal`, `g3_spoof`, `in_band_tg1`, `norm_fault`). Spoofed or conflicting phase tables that would violate intergreen safety clearances or block emergency-vehicle trunks are deterministically vetoed in `209` cycles (`2.09 µs` @ `100.0 MHz`), holding the frozen arterial green-wave backbone (`> 99.5 %` unchanged) while clamping local unsafe outputs via `pad_safe_en`.
2. **`KuramotoStormSimulator` — Phase-Coupled Urban Grid & Traffic Resynchronization (`REGISTER_F` Simulation):** Models $`N`$ coupled urban corridor / microgrid phase oscillators under severe storm or incident perturbations via the Kuramoto order parameter:

```math
R(t) e^{i\psi(t)} = \frac{1}{N}\sum_{k=1}^{N} e^{i\theta_k(t)}, \qquad \frac{d\theta_k}{dt} = \omega_k + \frac{K}{N}\sum_{j=1}^{N}\sin(\theta_j - \theta_k) + \eta_k(t)
```

   Rather than triggering chaotic city-wide re-solving when $`R(t)`$ dips during localized disruptions, `FALCON V7.0` applies bounded local phase detours (`1–3` intersections, analogous to `dirty_nets <= 12` surgical ECOs) anchored to `tai_heartbeat_o`, restoring macroscopic phase coherence ($`R(t) \ge 0.95`$) without global oscillation.
3. **`GhostStateMachineSimulator` — `5`-State Autonomous Edge Lifecycle & Thermal Survival:** Governs roadside and substation edge nodes across `DORMANCY -> LISTENING -> ACTIVATION -> MIGRATION -> THERMAL_PAUSE`, directly mirroring the hardware `jedi_gnc_tmr_tai` thermal/Canary state machine (`Gear /1` `100 MHz` boost -> `Gear /2` `50 MHz` @ `>= 82 °C` or `u_canary` pre-trip -> `Gear /4` `25 MHz` survival -> fail-closed `{ACT_EN_P, ACT_EN_N} = 2'b00` cut at `122 °C`).
4. **`V4.6-DOLPHIN` & `V4.6-PAUSE` — Zero-VRAM Unihemispheric Municipal Memory Homeostasis (`REGISTER_M`):** Couples `BANK_A` (`AWAKE_GATE`, live sensor/policy ingestion) and `BANK_B` (`DOLPHIN_SWEEP`, background consolidation across `49,365` embeddings in `1.191 s` = `41,451 vec/s` with `0 MB` GPU VRAM overhead) via atomic `0.764 ms` `LOCKSTEP_DMR_BRIDGE` handovers. Contradictory sensor feeds or adversarial dispatch prompts short-circuit in **`0.896 ms`** (`epistemic_pause: true`), writing conflict records append-only into the `512×64` `T_I/O` quarantine SRAM on `jedi_central_spine` instead of emitting hallucinated urban control actions.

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

---

## Appendix A. SYNC-38 Gate 38A Empirical Signoff & Chip-Wide Canary Closure (`jedi_central_spine` Mode B @ 100.0 MHz, `REGISTER_M`)

> [!IMPORTANT]
> **Gate 38A Signoff Receipt (`SYNC-38_GATE_38A_SPINE_MODE_B_100MHZ`, `2026-12-09T14:45:49Z`):** **`100 % PASS` (`COMPLETED` / `CLEAN_EXIT`, `12/12` Checkpoints Verified)** — `DRT-0199 = 0`, `OpenROAD Antenna = 0/0`, `LEF Overlaps = 0`, `3`-Corner standalone `OpenRCX + OpenSTA` (`WNS = 0.0000 ns`, `TNS = 0.0000 ns` across `TYP / FAST / SLOW`), **Chip-Wide Mode-B Canary Guardband (`+0.4857 ns` Lead / `1.0551×` Ratio)**, `DEF -> GDSII unpatched = 0` (`Metal1..Metal5`, `0` ghost cells), `23`-Window Flattened `±15 µm` Oasis Precheck (`0` interior hits), Full-Chip `IHP SG13G2` `KLayout 0.30.14` Deep DRC + Foundry Antenna (`0` violations across all `39` rule decks), `Netgen 1.5.272` Transistor-Level LVS (`Circuits match uniquely.`, `0` mismatches across `67,872` active Verilog instances / `1,672` ports), Zero-Default `Auditor v2` (`all_passed = True`), `15/15` Sentinel + Mode-B Unit Tests `PASS`, and `75/75` SHA-256-verified Gold-Seal artifacts locked read-only on Linux `ext4`, Windows `NTFS`, and `GEMINI-GITHUB/03_CODE-STAGING/gate38a_jedi_central_spine_gold_seal/`. All `V6.0` immutable silicon paths (`rtl/`, `rtl_v5/`, `rtl_v6/`, `formal_lean4/`, `vmax_alpha/ledger.py`, `app/`) and prior `.odb` backups remain `100 %` untouched (`git diff == 0`).

### A.1 Surgical Closure Chain (`ECO02U` -> `ECO02V` -> `ECO02W` + V7 GDSII Finisher)

1. **`ECO02U` (`rtl_v7_falcon/scripts/openroad_v7_38a_eco02u_freeze16217.tcl`):** Resolved the final localized `Metal3` short at `(1193.18, 154.88 µm)` on `eco02n_mc2.odb` by freezing `net16217` and routing `_001438_` locally around the obstruction (`DRT = 0`, `0` cell moves).
2. **`ECO02V` (`rtl_v7_falcon/scripts/openroad_v7_38a_eco02v_tai_closure.tcl`):** Closed the single remaining `2`-cycle multicycle setup path on `tai_heartbeat_o` from `-0.1303 ns` into positive slack (`+0.0148 ns` pre-`ECO02W`, **`+0.0036 ns` final post-`ECO02W` MET**; twin `act_en_p_o = +0.1551 ns` MET) via `12` short-net in-place drive-strength upsizes outside the SRAM exclusion halo (`_081367_`, `_079853_`, `_081366_`, `_079838_`, `_079827_`, `_076805_`, `_083733_` `nand2_1 -> nand2_2`; `_081502_` `nor2b_1 -> nor2b_2`; `_081264_`, `_068047_` `inv_1 -> inv_2`; `_079911_` `nor2_1 -> nor2_2`; `_064825_` `a21oi_1 -> a21oi_2`) plus `2`-net `Metal2` micro-closure (`_025910_`, `_025882_`). Untouched reference backup: `jedi_central_spine_eco02v_clean_backup.odb` (`SHA-256: bf74e469221ddb758c02b00783fc26faa4beebf97ece8de09b044df02a820afc`).
3. **`ECO02W` (`rtl_v7_falcon/scripts/openroad_v7_38a_eco02w_final_closure.tcl`):** Inserted `u_ant_ospi_clk_eco02w` (`sg13g2_antennanp`, `1440 nm`) + `FILLER_ECO02W_OSPI_F1` (`sg13g2_fill_1`, `480 nm`) in-place inside a `1920 nm` `sg13g2_decap_4` slot adjacent to `clkbuf_0_ospi_clk_i/A` (`0` cell shifts, `0` `detailed_placement`), curing all `18` cumulative `Ant.b_Metal5/TopMetal1/TopMetal2` foundry antenna violations on `ospi_clk_i` (`CAR 236.23 -> < 200.0`, `Antenna = 0`), and rerouted `_001438_` plus all `22` signal nets of `8` `1`-site-shifted neighbor cells (`_060347_`, `_067873_`, `_075236_`, `_068714_`, `_069980_`, `_080012_`, `_080572_`, `_081650_`) to exact LEF pin geometries (`DRT = 0`, `chipwide_lef_overlaps = 0`). Clean checkpoint backup: `jedi_central_spine_eco02w_clean_backup.odb` (`SHA-256: ea5abbb489bf1c3babd79a3a43bc518ed05ef5c19bbbc503cee4839e9ad05ab9`).
4. **Isolated V7 GDSII Boxed-Via, Notch & OBS-Bridge Finisher (`rtl_v7_falcon/scripts/v7_38a_def2gds_finisher.py`, `OP02` `max_cc = 5`, `semi = 0`):**
   * Closed all `11` boxed-in `Metal3` (`30/0`) stacked-via pads (`< 0.144 µm²` inside `760 nm` U-bridges) via DRC-verified `±420 nm` U-leg slides and stacked `Via2+Via3` track slides with `>= 50 nm` opposite-side endcaps (`unpatched = 0` across `Metal1..Metal5`: `Metal2 = 38,713/0`, `Metal3 = 8,193/0`, `Metal4 = 2,955/0`).
   * Closed the single `40 nm` same-wire `Metal1` (`8/0`) corner notch at `(1649.00, 73.92 µm)` via `O(1)` localized top-cell `Metal1` window scan (`v7_m1_notches_closed = 1`).
   * Promoted `_024151_`'s `960 nm` `Metal1` jumper at `(1232.64..1233.60, 78.12..78.54 µm)` onto DRC-clean `Metal2` (`220 nm` `M2.b` clearance, `50 nm` `V2.c1` E/W endcaps), isolating `_079911_` (`sg13g2_nor2_2`)'s internal series-PMOS `OBS LAYER Metal1` strap `net1` (`v7_obs_m1_jumpers_promoted = 1`), and normalized explicit `.VDD(VDD)`/`.VSS(VSS)` supply pins on `7` `do_not_touch` ECO hold buffers (`eco_hold_buf_1..5`, `eco02c_hold_buf_1..2`) in `jedi_central_spine_pwr.v` and `openroad_v7_38a_purify_export.tcl`.

### A.2 3-Corner Standalone `OpenRCX + OpenSTA` & Chip-Wide Mode-B Canary Table (`REGISTER_M`)

```math
t_{\text{spine,crit,typ}} = 8.4655\text{ ns} < t_{\text{tile,crit,typ}} = 8.8142\text{ ns} < t_{\text{canary,typ}} = 9.2999\text{ ns} < T_{\text{clk}} = 10.0000\text{ ns}
```

| Corner / Verification Gate | Clock / Mode | WNS / TNS | Worst Setup Slack | Worst Hold Slack | Additional Verified Metrics (`03_38a_sta.json`) | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`TYP` (`1.20 V`, `+25 °C`)** | `100.0 MHz` (`10.0 ns`) | `0.0000 / 0.0000 ns` | **`+1.5345 ns`** (`1`-Cycle Func)<br>**`+0.0036 ns`** (`2`-Cycle `tai_heartbeat_o`) | **`+0.1085 ns`** (`clk_ospi`) | `t_spine_crit_typ = 8.4655 ns <= 8.8000 ns`, `SDC errors = 0`, `unmapped SPEF = 0` | **PASS** |
| **`FAST` (`1.32 V`, `-40/-55 °C`)** | `100.0 MHz` + Gear `/4` | `0.0000 / 0.0000 ns` | **`+5.6082 ns`** | **`+0.0222 ns`** | `SRAM A_DIN[46..50] Hold = +0.2326 .. +0.4976 ns`, `DMA/Core Leaks = 0`, `Gear4 = 0.0 / 0.0 ns` | **PASS** |
| **`SLOW` (`1.08 V`, `+125 °C`)** | `50.0 MHz` (`Gear /2`) + Gear `/4` | `0.0000 / 0.0000 ns` | **`+1.2474 ns`** | **`+0.1529 ns`** | `DMA/Core Leaks = 0`, `Gear4 = 0.0 / 0.0 ns`, `SDC errors = 0`, `unmapped SPEF = 0` | **PASS** |
| **Chip-Wide Canary Guardband** | `TYP 100.0 MHz` (`80`-Stage `u_canary`) | — | **`+0.4433 ns`** (`margin < 10 ns = 0.7001 ns`) | — | `t_canary_typ = 9.2999 ns` vs. `t_chip_crit_max = 8.8142 ns` -> **`Lead = +0.4857 ns` (`>= +0.4500 ns`)**, **`Ratio = 1.0551×` (`>= 1.0500×`)**, `Lead over Spine = +0.8344 ns` | **PASS** |

### A.3 Foundry DRC/Antenna, Transistor-Level LVS, Auditor v2 & SHA-256 Gold-Seal Ledger

* **Linux `ext4` Gold-Seal (`75/75` files `sha256sum -c OK`, `readonly_locked = True`):** `/home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_modeB_100mhz_20261208/`
* **Windows `NTFS` Gold-Seal Mirror (`75/75` files `sha256sum -c OK`, `attrib +R`):** `C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/`
* **Google Drive Staging Vault:** `GEMINI-GITHUB/03_CODE-STAGING/gate38a_jedi_central_spine_gold_seal/`

| Sealed Gate 38A Artifact / Raw Provenance Report | Verified Metrics | SHA-256 Digest |
| :--- | :--- | :--- |
| `SHA256_MANIFEST.json` | `75/75` Gold-Seal Master Manifest | `3603df4315926d02505d1b985b6f1e13c64d69a0e83dcdf6c1ee90d8558a84b9` |
| `jedi_central_spine.gds` | `69,234,418 B`, `0` ghost cells, `unpatched = 0`, `TM1/TM2 = 0` | `a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa` |
| `jedi_central_spine.lef` | `SIZE 3100 BY 580 ;`, `TopMetal1/2 unobstructed` | `db86ad966122150715943bee9b71e7d0e7a69b527a8755ead1b65bd23b3b3d88` |
| `jedi_central_spine_pwr.v` | `67,872` active instances, `24` TMR refs, `2× lgcp_1`, `pad_safe_en`, `u_canary` | `8903c6b1fc31a0b49322e51970653932242ea378d5fe197775fae527b56cfa20` |
| `jedi_central_spine_typ.lib` | Characterized `TYP` (`1.20 V`, `+25 °C`, `100 MHz`) Liberty model | `32f7de2702380fe53d7ee8d955a95d3ddaa8b4edd6d258c7dd7ccbd47fcdbc61` |
| `jedi_central_spine_fast.lib` | Characterized `FAST` (`1.32 V`, `-40/-55 °C`, `100 MHz`) Liberty model | `66ea1e4ad22de45ce7fa3c0388f5069f247bd8488e7fdd8ea462d9d9cbac15d3` |
| `jedi_central_spine_slow.lib` | Characterized `SLOW` (`1.08 V`, `+125 °C`, `50 MHz`) Liberty model | `86150556a0bafb6905587ec3e1fe09ae6218e16e34ce67edbbb2fad2ae67bc32` |
| `jedi_central_spine_routed.odb` | Final routed OpenDB (`DRT = 0`, `Antenna = 0`) | `cf7292c6c9b35ea4552e94dd70ebfba10baaf17d931d14bfa4701920fa7505f0` |
| `jedi_central_spine_routed.def` | Final routed DEF (`3100 × 580 µm`) | `43b012552914e1c15e6f7ca64fa3e04ca31d94e0b84a93bb6974151444e181ba` |
| `jedi_central_spine_routed.v` | Final routed gate-level Verilog netlist | `9551c395ed649a149372255734c7ab5a3d23a984b1450aba0304a5abd388a9c0` |
| `jedi_central_spine.spef` | `OpenRCX` parasitic extraction (`0` unmapped nets) | `2f955d7c0eed026f2b3ab2a5c22735acedb21687aab17a9b79a267fa43b98396` |
| `jedi_central_spine_drc_summary.json` | `39/39` KLayout `0.30.14` deep DRC + Antenna tables = **`0` violations** (`rc = 0`) | `c4855341126bf2164837cfecf8b2fe581824c38c871d5132ecd5059db4a9db76` |
| `jedi_central_spine_jedi_central_spine_full.lyrdb` | Raw merged KLayout DRC database (`0` items) | `47d2559d7076361554e5dee87b1ecc70c4127eb8f1ee2dcbbf5171992079fcc7` |
| `jedi_central_spine_lvs_summary.json` | `Netgen 1.5.272` LVS: **`Circuits match uniquely.` (`0` mismatches)** | `ff9db46585bafa4bf3c1c93ed7c1ae78654fd6925c95fd480d2acf03d0406a93` |
| `jedi_central_spine_netgen_comp.out` | Raw `Netgen 1.5.272` comparison report (`67,440 == 67,440` devices, `67,321 == 67,321` nets) | `0c7053b5d6055c7d3d86ef6486db813a06713316d1a7d68fc3742d8311a5061a` |
| `jedi_central_spine_gds_audit.json` | Layer & min-area audit (`23`-window precheck `0` hits) | `af9d557b359e095e87d5b5d3ef5c35539a588658fdaa3b492d86f8ca984008ce` |
| `gate38a_sta_summary.json` | `3`-Corner `OpenSTA` + Canary + `.lib` hashes (`03_38a_sta.json`) | `e0614cc4e7a183c531168404298ab43d4a2f6d60972eef0b1d8e8529cf8a7e2b` |
| `jedi_central_spine_auditor_v2.json` | Zero-Default `Auditor v2` (`all_passed = True`) | `deff9257dcbd55494c74a2ad47298d7c52e8291e9d467aceaa1da340b5b5fff3` |
