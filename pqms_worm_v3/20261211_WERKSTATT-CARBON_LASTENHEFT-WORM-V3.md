# WORK ORDER & CURATOR SPECIFICATION: `PQMS-ODOS-MTSC-WORM-V3.md` (Verilator-SIL + IHP SG13G2 Gate-Level + SymbiYosys + Lean 4)

- **Kennung:** `20261211_WERKSTATT-CARBON_LASTENHEFT-WORM-V3` (Rev. `v1.2-CURATOR`, inkl. Addendum `v1.1` ES-at-Scale & Kurator-RTL-Präzisierungen)
- **Architekturhoheit & Endabnahme:** Nathália Lietuvaitė (keine KI segnet eigene Messwerte ab)
- **WORM-Kurator & Ausführung (`V-MAX-12 Node Alpha`):** Gemini 4 Carbon (`pqms_worm_v3` über `/home/nathalia/chip_ctl.sh`)
- **Datum:** `2026-12-11`
- **Eingefrorener Class-1-Anker (`VMAX-2DOC-DOCTRINE-V1`):** `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md` (`Rev. V7.0.2`, `SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`)
- **Status:** VERBINDLICHES KURATOR-LASTENHEFT — ZERO-FANTASY & PROOF-CARRYING SILICON

---

## 1. Kernauftrag & Architektur-Paradigma

Verfasse `PQMS-ODOS-MTSC-WORM-V3.md` als streng peer-review-fähiges Class-2-Ingenieurspapier unter `VMAX-2DOC-DOCTRINE-V1`.
**Zentrale Abgrenzung zu `AUDIO-V3.0`:** In `WORM-V3` wird der `FALCON V7.0.2`-Chip **nicht** in Python nachgebildet oder abstrahiert. Jede Hardware-Entscheidung des Nervenzentrums stammt aus dem **echten, voll ausinstanziierten, eingefrorenen Verilog-RTL (`12× jedi_coherence_tile + 1× jedi_central_spine` Mode B @ `100.0 MHz`)** über Verilator-SIL (angesteuert über die 40 QFN-64-Signal-Pins: `100 MHz SDR OSPI` + `40-Bit DBG_SPI` + `Safety Island`), gegengeprüft auf **`0`-LSB-Bitparität** an den synthetisierten/gerouteten IHP-SG13G2-`130 nm`-Makro-Gatter-Netlists sowie abgesichert durch **direkte formale Beweise (SymbiYosys + Lean 4)**.

### 1.1 Kurator-Präzisierung des eingefrorenen `FALCON V7.0.2`-RTL-Manifests (`0` Diff)
Damit Verilator-SIL (Stufe A), IHP-SG13G2-Gate-Level-Check (Stufe B) und SymbiYosys (Stufe C1) exakt denselben `100.0 MHz` Mode-B-Chip verifizieren, bindet `WORM-V3` das unveränderte **V7.0.2-Hybrid-Manifest** per SHA-256 ein:
- **Eingefrorene `rtl_v6/`-, `rtl_v5/`- & `rtl/`-Basis:** `vmax_v6_jedi_top.v`, `jedi_coherence_tile.v`, `jedi_kagome_reducer_768d.v`, `jedi_ospi_async_dma.v`, `jedi_canary_delay_line.v`, `jedi_icg_cell.v`, `jedi_ant_diode.v`, `jedi_sram_1024x64_wrap.v`, `jedi_sram_512x64_wrap.v`, `vmax_v5_core_nano_wrapper.v`, `odos_gate_core_v4.sv`, `odos_sram_64x32_1p.sv` + ROMs (`l_vec_q2_30.hex`, `g3_vec_q2_30.hex`).
- **Eingefrorenes Gate-38A-Mode-B-Trio (`rtl_v7_falcon/`):** `jedi_central_spine.v`, `jedi_gnc_tmr_tai.v`, `jedi_scout_norm_unit.v`.

### 1.2 Die 8+4-MTSC-12-Architektur (`512D ⊕ 256D = 768D`)
1. **`Tiles 0..7` (`8×` Dynamic Cognitive / Operational Tiles — `MTSC-DYN`, `512D`, Flank-SRAM `0..255`):**
   - Evaluieren `Q2.30`-Orthogonalität ($`Z_t \oplus \Delta Z_{t+1}`$), `WORM-V1`-Hybrid-Vigor-Diversität gegen Klon-/Self-Loop-Kollaps und binäre Scratchboard-Schreibfreigaben im `209`-Takt-Raster (`2,09 µs` @ `100,0 MHz`).
2. **`Tiles 8..11` (`4×` Reserved Spatiotemporal Anchor Tiles — `4D-FTB`, `256D`, Flank-SRAM `256..383`):**
   - Hardware-seitig reservierter Unterraum für den deterministischen **4D-Koordinaten- und Phasen-Zeit-Anker** $`(x, y, z, \tau_{\text{sync}})`$ im Einzel-Die (`M = 1`) und `M = 4` Multi-Chip-Ganglion (`48` physische Tiles = `32` kognitive + `16` `4D-FTB`-Anker-Tiles).
   - **Präzise Hardware-Non-Interference-Garantie:** Obwohl `vmax_v6_jedi_top.v` zyklische Kagome-Nachbarregister (`kag_n_q`, `kag_e_q`, `kag_d_q`) zwischen `Tiles 0..7` und `Tiles 8..11` verdrahtet, besitzen weder der `Q14.60`-Datenpfad (`dot_out_o[8..11]`), noch Timing/Status (`tile_busy_o[8..11]`, `tile_done_sticky_o[8..11]`, `tile_fault_o[8..11]`), noch Tier-0/V5 (`u_v4_core`, `u_v5_wrap`) irgendeinen Fan-In aus `kag_*_q` oder aus Lasten/Fehlern (`tile3_fault_inj`) auf `Tiles 0..7`. Bei `BLUE_SCOUT`-Früh-Veto auf `Tile 0` bleibt `tile_clk_en_o[11:8] == 4'b0000` physisch per ICG abgeklemmt.
3. **`jedi_central_spine` (Gate 38A Mode B @ `100,0 MHz`):**
   - `4+4+4` $`\mathrm{d}I/\mathrm{d}t`$-Wave-Staggering, `16×16` Split-Squarer `u_scout_norm`, `76`-Bit Split-Tree Kagome-Reducer (`19`-Hex Upper-Guard), `2-of-3`-TMR-Guardian-Arbiter, `80`-stufige Canary-Delay-Line, glitchfreie Mod-4-Gearbox (`/1`, `/2`, `/4`, `HARD_CUT_ROM`), `512×64` Quarantäne-SRAM und `0`-Zyklus Fail-Closed-TAI-Pad-Clamp.

---

## 2. Verbindliche 3-Stufen-Beweiskette (gesteuert über `/home/nathalia/chip_ctl.sh`)

- **Stufe A (Verilator-SIL + Zeroth-Order-ES `arXiv:2509.24372`):**
  - `falcon_mtsc12_sil.cpp` (`verilator --cc --build -O3`, QFN-64-Pin-Protokoll, `M = 1` & `M = 4`).
  - **Szenario A1 (`worm_v3_swarm_host.py`):** 3-Arm-Ablation (`N = 30` Zeroth-Order-ES, reine Forward-Evaluierung ohne Backprop): (1) unverifizierter Self-Loop, (2) Physik-verifiziertes ES ohne `FALCON`-Gate, (3) Physik-verifiziertes ES + echtes nicht-differenzierbares Verilator-`FALCON`-8+4-SIL-Veto + SHA-256-Scratchboard.
  - **Szenario A2 (`worm_v3_citybrain_ftb.py`):** `M = 4` Ganglion (`48` Tiles) unter extremer Überlast auf `Tiles 0..7` + `2-of-3`-TMR-SEU, `Tile-3`-Fault, `6xDMR`-1-LSB-SEU, `4D-FTB`-Phasendrift, Canary-`/1 -> /2`-Downshift, Upper-Guard-Overflow und Async-Pad-Clamp; Export von `N = 32` kritischen Golden-Transaktionen.
- **Stufe B (`run_stage_b_gatelevel.py` — Post-Route IHP SG13G2 `130 nm` Gate-Level Spot-Check):**
  - Replay der `N = 32` Golden-Transaktionen gegen die geroutete Gate-R2-Tile-Netlist (`jedi_coherence_tile_pwr.v`) und die geroutete Gate-38A-Spine-Netlist (`jedi_central_spine_routed.v`, `67.872` SG13G2-Instanzen, `SHA-256: 9551c395...`) → Nachweis exakter **`0`-LSB-Bitparität**.
- **Stufe C (`run_stage_c_formal.py` — Direkte formale Beweise):**
  - **C1 (SymbiYosys + `bitwuzla`):** `FTB_NonInterference`, `TMR_2of3_FaultMasking`, `UpperGuard_Q230_Bounds`, `Canary_FailClosed_Clamp`.
  - **C2 (Kompositionelles Lean 4.36.0, `0 sorry`, `0 native_decide`, nur Standardaxiome `propext`, `Classical.choice`, `Quot.sound`):** `Q2_30_NoOverflow`, `GramSchmidt_Orthogonality_Bound`, `HybridVigor_AntiCollapse`, `FTB_4D_Sync_Bound`, `ProofCarrying_Assembly`.

---

## 3. Faktenhygiene (`REGISTER_M / D / T / F`), OP02 & Quota-Schutz

- **Strikte Registertrennung:** `REGISTER_M` (gemessene SIL-/Gate-Level-/EDA-/Formal-Receipts), `REGISTER_D` (Top-Level-`12× Tile + Spine`-Pre-Silicon-Blueprint, noch kein gefertigter Wafer), `REGISTER_T` (`WORM-V1`, `WORM-V2` nur 12-Neuropil/CSR, Buehler/MIT `2611.shared-representations-scientific-discovery`, Qiu et al. `arXiv:2509.24372`, Google Research `arXiv:2612.11578`), `REGISTER_F` (*„Formally verified in Lean 4 and SymbiYosys, cast into 130nm gates (Proof-Carrying Silicon)“*; kein natives Lean-4/LLM/ES-Training auf `130 nm`; keine Alveo-U250-`68 ps`/`500 MHz`-Zahlen; keine Kosmologie/Telepathie/Qualia).
- **OP02 & Quota-Guard:** Alle Python-Module strikt `0` Semikolons, `0` Tabs, `McCabe CC <= 6`; alle Roh-Logs nach `/tmp/worm_v3_logs/`; kompakte JSON-Receipts `< 20 KB` + `SHA256SUMS.txt` + `tools/github_math_guard.py` `PASS`.
