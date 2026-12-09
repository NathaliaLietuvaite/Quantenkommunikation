# Appendix A — SYNC-38 Gate 38A Physical Signoff & Chip-Wide Canary Closure (`jedi_central_spine` Mode B @ 100.0 MHz, `REGISTER_M`)

> [!IMPORTANT]
> **Audit Verdict (`SYNC-38_GATE_38A_SPINE_MODE_B_100MHZ`):** **`100 % PASS` (`COMPLETED` / `CLEAN_EXIT`, `2026-12-09T14:45:49Z`)** — Alle 12 Pipeline-Checkpoints verifiziert, `DRT = 0`, `3`-Corner `OpenRCX + OpenSTA` geschlossen (`WNS = 0.0000 ns`, `TNS = 0.0000 ns`), Chip-weiter Canary-Guardband erfüllt (`+0.4857 ns` Lead / `1.0551×` Ratio), `GDS unpatched = 0`, `23`-Window-Oasis-Precheck (`0` Hits), Full-Chip `KLayout 0.30.14` Deep-DRC + Antenna (`0` Verletzungen über alle Regelwerke), `Netgen 1.5.272` Transistor-LVS (`Circuits match uniquely.`, `0` Mismatches), `Auditor v2` (`all_passed = true`) und persistentes Dual-Filesystem-Gold-Seal (`75/75` SHA-256-verifizierte Dateien, Read-Only versiegelt auf Linux `ext4` und Windows `NTFS`). Unveränderliche V6.0-Siliziumpfade (`rtl/`, `rtl_v5/`, `rtl_v6/`, `formal_lean4/`, `vmax_alpha/ledger.py`, `app/`) sowie alle Vor-Backups sind zu `100 %` unangetastet (`git diff == 0`).

---

## A.1 Macro Identity & Physical Footprint

| Parameter | Verifizierter Signoff-Wert | Quelle / Nachweis |
| :--- | :--- | :--- |
| **Top-Cell / Gate** | `jedi_central_spine` (`SYNC-38 Gate 38A`, Mode B) | [GATE_38A_SIGNOFF_REPORT.json](file:////wsl.localhost/Ubuntu/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/build/sync38_mode_b/GATE_38A_SIGNOFF_REPORT.json) |
| **Foundry / PDK** | `IHP SG13G2 130 nm` Open-Source BiCMOS (`sg13g2_stdcell` + `4× RM_IHPSG13_1P_512x64_c2_bm_bist`) | [jedi_central_spine_auditor_v2.json](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/jedi_central_spine_auditor_v2.json) |
| **Abmessungen (`SIZE`)** | `3100.0 µm × 580.0 µm` (`1.798 mm²`), `TopMetal1/2 = 0 / 0 µm` (`unobstructed`) | [jedi_central_spine.lef](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/jedi_central_spine.lef) |
| **GDSII-Stream** | `69,234,418 Bytes`, `216` GDS-Zellen, `ghost_cell_count = 0`, `macro_resolution_mode = 0` | [jedi_central_spine_gds_audit.json](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/jedi_central_spine_gds_audit.json) |
| **Netzlisten-Umfang** | `67,872` aktive Verilog-Instanzen (`67,440` LVS-Devices, `67,321` Netze), `1,672` Top-Ports, `287` SRAM-Pins | [jedi_central_spine_lvs_summary.json](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/jedi_central_spine_lvs_summary.json) |
| **Sicherheits-Anker (`dont_touch`)** | `24` TMR-Repliken, `2× sg13g2_lgcp_1` Root-ICGs, `pad_safe_en`, `80`-Stage `u_canary` erhalten | [jedi_central_spine_pwr.v](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/jedi_central_spine_pwr.v) |

---

## A.2 Chirurgischer Physical-, Timing- & GDSII-Closure (`ECO02U` → `ECO02V` → `ECO02W` + V7 Finisher)

```mermaid
flowchart LR
    U["ECO02U: Freeze net16217 & reroute _001438_ (M3-Short -> DRT=0)"] --> V["ECO02V: 12 Cell-Swaps + 2-Net M2 Closure (tai_heartbeat_o MET)"]
    V --> W["ECO02W: ospi_clk_i Antenna-Diode + 8-Cell Pin-Exact Reroute (Ant=0, DRT=0)"]
    W --> F["V7 GDSII Finisher: 11 Boxed-M3 + 1 M1-Notch + 1 M2-OBS-Bridge (DRC=0, LVS=0)"]
    F --> S["Gold-Seal: Linux ext4 + Windows NTFS (75/75 SHA-256 +R)"]
```

1. **`ECO02U` — Chirurgische `Metal3`-Short-Auflösung (`openroad_v7_38a_eco02u_freeze16217.tcl`):**
   - Löste den letzten verbleibenden `Metal3`-Kurzschluss bei `(1193.18, 154.88 µm)` auf `eco02n_mc2.odb` durch Einfrieren von `net16217` und lokales Ausweichen von `_001438_` auf `DRT = 0` (`0` Zellverschiebungen).
2. **`ECO02V` — `2`-Cycle-Multicycle-TAI-Timing-Closure (`openroad_v7_38a_eco02v_tai_closure.tcl`):**
   - Hob den einzigen verbliebenen `2`-Cycle-Multicycle-Pfad auf `tai_heartbeat_o` von `-0.1303 ns` über `12` Kurznetz-Drive-Strength-Swaps außerhalb der SRAM-Sperrzone in den positiven Bereich (`+0.0148 ns` vor `ECO02W`, **`+0.0036 ns` final MET**; Zwillingspfad `act_en_p_o = +0.1551 ns` MET):
     - `sg13g2_nand2_1 → sg13g2_nand2_2`: `_081367_`, `_079853_`, `_081366_`, `_079838_`, `_079827_`, `_076805_`, `_083733_`
     - `sg13g2_nor2b_1 → sg13g2_nor2b_2`: `_081502_`
     - `sg13g2_inv_1 → sg13g2_inv_2`: `_081264_`, `_068047_`
     - `sg13g2_nor2_1 → sg13g2_nor2_2`: `_079911_`
     - `sg13g2_a21oi_1 → sg13g2_a21oi_2`: `_064825_`
     - Zuzüglich `2`-Netz-`Metal2`-Micro-Closure (`_025910_`, `_025882_`).
   - Unangetastetes `ECO02V`-Referenz-Backup: `jedi_central_spine_eco02v_clean_backup.odb` (`SHA-256: bf74e469221ddb758c02b00783fc26faa4beebf97ece8de09b044df02a820afc`, `2,318,399,490 Bytes`).
3. **`ECO02W` — Antennen- & LEF-Pin-Signoff-Closure (`openroad_v7_38a_eco02w_final_closure.tcl`):**
   - Fügte `u_ant_ospi_clk_eco02w` (`sg13g2_antennanp`, `1440 nm`) + `FILLER_ECO02W_OSPI_F1` (`sg13g2_fill_1`, `480 nm`) exakt passgenau (`1920 nm`) in einen `sg13g2_decap_4`-Slot direkt an `clkbuf_0_ospi_clk_i/A` ein (`0` Zellverschiebungen, `0` `detailed_placement`) und eliminierte damit alle `18` kumulativen `Ant.b_Metal5/TopMetal1/TopMetal2`-Antennenverletzungen auf `ospi_clk_i` (`CAR 236.23 → < 200.0`, `Antenna = 0/0`).
   - Routete `_001438_` (Beseitigung eines doppelten `Via1`-Cuts `V1.a`) sowie alle `22` Signalnetze von `8` zuvor um `1` Site verschobenen Nachbarzellen (`_060347_`, `_067873_`, `_075236_`, `_068714_`, `_069980_`, `_080012_`, `_080572_`, `_081650_`) pin-exakt neu (`DRT = 0`, `chipwide_lef_overlaps = 0`).
   - Verifiziertes `ECO02W`-Checkpoint-Backup: `jedi_central_spine_eco02w_clean_backup.odb` (`SHA-256: ea5abbb489bf1c3babd79a3a43bc518ed05ef5c19bbbc503cee4839e9ad05ab9`, `2,497,836,723 Bytes`).
4. **Isolierter V7-GDSII-Finisher & LVS-Power-Normalisierung ([v7_38a_def2gds_finisher.py](file:////wsl.localhost/Ubuntu/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/rtl_v7_falcon/scripts/v7_38a_def2gds_finisher.py), [gate38a_mode_b_runner.py](file:////wsl.localhost/Ubuntu/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/rtl_v7_falcon/scripts/gate38a_mode_b_runner.py)):**
   - **Boxed-`Metal3`-Min-Area-Closure (`v7_boxed_m3_pads_closed = 11`):** Löst alle in `760 nm`-U-Brücken eingeschlossenen gestapelten `Via2+Via3`-Pads (`< 0.144 µm²`) über DRC-geprüfte `±420 nm`-U-Leg-Slides und vertikale Via-Slides mit `≥ 50 nm` gegenüberliegenden Endcaps (`unpatched = 0` auf `Metal1..Metal5`).
   - **Lokalisierter `O(1)`-`Metal1`-Notch-Closer (`v7_m1_notches_closed = 1`):** Schließt die einzelne `40 nm`-Same-Wire-`Metal1`-Ecke bei `(1649.00, 73.92 µm)` auf dem `5 nm`-Grid.
   - **`OBS Metal1`-zu-`Metal2`-Brückenhebung (`v7_obs_m1_jumpers_promoted = 1`):** Hebt die `960 nm` kurze `Metal1`-Brücke des Netzes `_024151_` bei `(1232.64..1233.60, 78.12..78.54 µm)` vollständig auf `Metal2` (`220 nm` `M2.b`-Freiraum, `50 nm` `V2.c1`-E/W-Endcaps) und isoliert damit den internen Serien-PMOS-`Metal1`-Knoten `net1` der in `ECO02V` hochgestuften Zelle `_079911_` (`sg13g2_nor2_2`).
   - **Explizite `.VDD(VDD)`/`.VSS(VSS)`-Normalisierung:** Ergänzt die durch OpenROAD `ODB-0383` ausgelassenen Power-Pins an den `7` `do_not_touch`-Hold-Buffern (`eco_hold_buf_1..5`, `eco02c_hold_buf_1..2`) in `jedi_central_spine_pwr.v` sowie direkt in [openroad_v7_38a_purify_export.tcl](file:////wsl.localhost/Ubuntu/home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP/rtl_v7_falcon/scripts/openroad_v7_38a_purify_export.tcl). Alle `12` Python-Module unter `rtl_v7_falcon/` bestehen das `OP02`-AST-Qualitätsaudit (`max_cyclomatic_complexity = 5`, `semicolon_packers = 0`, `ctrl_chars = 0`).

---

## A.3 3-Corner Standalone `OpenRCX + OpenSTA` & Chip-Wide Canary Guardband

Die physikalische Mode-B-Ordnung aller kritischen Pfade unter `TYP` (`1.20 V`, `+25 °C`, `100.0 MHz`, `T_clk = 10.0000 ns`) ist strikt eingehalten:

```math
t_{\text{spine,crit,typ}} = 8.4655\text{ ns} < t_{\text{tile,crit,typ}} = 8.8142\text{ ns} < t_{\text{canary,typ}} = 9.2999\text{ ns} < T_{\text{clk}} = 10.0000\text{ ns}
```

| PVT-Corner / Prüfung | Takt / Modus | WNS / TNS | Kritischer Setup-Slack | Kritischer Hold-Slack | Zusatz- & Dual-Mode-Invarianten | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`TYP`** (`1.20 V`, `+25 °C`) | `100.0 MHz` (`10.0 ns`) | `0.0000` / `0.0000 ns` | **`+1.5345 ns`** (`1`-Cycle Functional)<br>**`+0.0036 ns`** (`2`-Cycle `tai_heartbeat_o`) | **`+0.1085 ns`** (`clk_ospi`) | `t_spine_crit_typ = 8.4655 ns <= 8.8000 ns`, `SDC errors = 0`, `unmapped SPEF = 0` | **PASS** |
| **`FAST`** (`1.32 V`, `-40/-55 °C`) | `100.0 MHz` + Gear `/4` | `0.0000` / `0.0000 ns` | **`+5.6082 ns`** | **`+0.0222 ns`** | `SRAM A_DIN[46..50] Hold = +0.2326 .. +0.4976 ns`, `DMA/Core Leaks = 0`, `Gear4 Setup/Hold = 0.0 / 0.0 ns` | **PASS** |
| **`SLOW`** (`1.08 V`, `+125 °C`) | `50.0 MHz` (`20.0 ns` Gear `/2`) + Gear `/4` | `0.0000` / `0.0000 ns` | **`+1.2474 ns`** | **`+0.1529 ns`** | `DMA/Core Leaks = 0`, `Gear4 Setup/Hold = 0.0 / 0.0 ns`, `SDC errors = 0`, `unmapped SPEF = 0` | **PASS** |
| **Chip-Wide Canary Guardband** | `TYP 100.0 MHz` (`80`-Stage `u_canary`) | — | **`+0.4433 ns`** (`margin < 10 ns = 0.7001 ns`) | — | `t_canary_typ = 9.2999 ns` vs. `t_chip_crit_max = 8.8142 ns` → **`Lead = +0.4857 ns`** (`≥ +0.4500 ns`), **`Ratio = 1.0551×`** (`≥ 1.0500×`), `Lead over Spine = +0.8344 ns` | **PASS** |

---

## A.4 Physical Verification, Transistor-Level LVS & Zero-Default Auditor v2

| Signoff-Gate | Tool / Runset | Geprüfter Umfang & Messwerte | Ergebnis |
| :--- | :--- | :--- | :--- |
| **OpenROAD PnR & Antenna** | `OpenROAD` (`Stage 02t`) | `DRT-0199 = 0` (`drt.rpt = 0 Bytes`), `Antenna Net/Pin = 0 / 0`, `LEF Overlaps = 0`, `TopMetal1/2 = 0 / 0 µm` | **PASS** |
| **DEF → GDSII Layer & Min-Area Audit** | `KLayout 0.30.13` (`v7_38a_def2gds_finisher.py`) | `Metal1: 0/0`, `Metal2: 38,713/0`, `Metal3: 8,193/0`, `Metal4: 2,955/0`, `Metal5: 0/0` (`unpatched = 0` auf allen Layern), `ghost_cell_count = 0` | **PASS** |
| **Flattened `±15 µm` Oasis Precheck** | `KLayout 0.30.14` (`--run_mode flat --mp 4 --no_density`) | `23` Oasis-Fenster (`±11.0 µm` Innenbereich), **`interior_hits = 0`** | **PASS** |
| **Full-Chip Foundry DRC + Antenna** | `KLayout 0.30.14` (`run_drc.py --run_mode deep --mp 2 --no_density --antenna`) | Alle `39` FEOL-, BEOL-, Geometrie-, Pin-, Forbidden-, Maximal- & Antennen-Regelwerke über `3100 × 580 µm`: **`returncode = 0`**, **`feol_beol_antenna_violations = 0`**, `violations_by_rule = {}` | **PASS** |
| **Full-Chip Transistor-Level LVS** | `Netgen 1.5.272` + `KLayout 0.30.14` LVS-Extraktor | `67,872` Verilog-Instanzen (`67,440` Devices, `67,321` Netze, `1,672` Ports, `287` SRAM-Pins, `2,161` MOSFET-Defs): **`Circuits match uniquely.`**, **`lvs_mismatches = 0`** | **PASS** |
| **Zero-Default Signoff Auditor v2** | `v6_jedi_macro_audit.py` (`v2.0-zero-defaults`) | Kreuzverifikation aller `SHA-256`-Bindungen (`GDS`, `LEF`, `_pwr.v`, `3× .lib`, `DRT`, `DRC .lyrdb`, `Netgen comp.out`, `3× STA`, `dont_touch`, `Canary`): **`all_passed = true`** | **PASS** |
| **Mode-B & Sentinel Regressions-Suite** | `pytest` (`15/15` Tests) | `test_telemetry_sentinel.py` (`10/10 PASS`) + `test_rtl_v7_falcon_mode_b.py` (`5/5 PASS`, inkl. `209`-Cycle KAT/Canary/Scout-Sim, `2,000`-Vektor-CoSim & Immutable-Silicon-Guard) | **PASS** |

---

## A.5 Revisionssicheres SHA-256-Provenance-Register

### A.5.1 Persistente Gold-Seal-Archive (`75/75` verifizierte Dateien, Read-Only gesperrt)

- **Linux `ext4` Gold-Seal (`chmod a-w`):** `/home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_modeB_100mhz_20261208` (`verified_files = 75`, `readonly_locked = true`)
- **Windows `NTFS` Gold-Seal Mirror (`attrib +R`):** [SHA256SUMS.txt](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/SHA256SUMS.txt) · [SHA256_MANIFEST.json](file:///C:/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208/SHA256_MANIFEST.json)

### A.5.2 Primäre Signoff-Artefakte (`16` Hauptdateien)

| Artefakt | SHA-256-Prüfsumme |
| :--- | :--- |
| `SHA256_MANIFEST.json` | `3603df4315926d02505d1b985b6f1e13c64d69a0e83dcdf6c1ee90d8558a84b9` |
| `jedi_central_spine.gds` | `a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa` |
| `jedi_central_spine.lef` | `db86ad966122150715943bee9b71e7d0e7a69b527a8755ead1b65bd23b3b3d88` |
| `jedi_central_spine_pwr.v` | `8903c6b1fc31a0b49322e51970653932242ea378d5fe197775fae527b56cfa20` |
| `jedi_central_spine_typ.lib` | `32f7de2702380fe53d7ee8d955a95d3ddaa8b4edd6d258c7dd7ccbd47fcdbc61` |
| `jedi_central_spine_fast.lib` | `66ea1e4ad22de45ce7fa3c0388f5069f247bd8488e7fdd8ea462d9d9cbac15d3` |
| `jedi_central_spine_slow.lib` | `86150556a0bafb6905587ec3e1fe09ae6218e16e34ce67edbbb2fad2ae67bc32` |
| `jedi_central_spine_routed.odb` | `cf7292c6c9b35ea4552e94dd70ebfba10baaf17d931d14bfa4701920fa7505f0` |
| `jedi_central_spine_routed.def` | `43b012552914e1c15e6f7ca64fa3e04ca31d94e0b84a93bb6974151444e181ba` |
| `jedi_central_spine_routed.v` | `9551c395ed649a149372255734c7ab5a3d23a984b1450aba0304a5abd388a9c0` |
| `jedi_central_spine.spef` | `2f955d7c0eed026f2b3ab2a5c22735acedb21687aab17a9b79a267fa43b98396` |
| `jedi_central_spine_gds_audit.json` | `af9d557b359e095e87d5b5d3ef5c35539a588658fdaa3b492d86f8ca984008ce` |
| `jedi_central_spine_drc_summary.json` | `c4855341126bf2164837cfecf8b2fe581824c38c871d5132ecd5059db4a9db76` |
| `jedi_central_spine_lvs_summary.json` | `ff9db46585bafa4bf3c1c93ed7c1ae78654fd6925c95fd480d2acf03d0406a93` |
| `gate38a_sta_summary.json` (`03_38a_sta.json`) | `e0614cc4e7a183c531168404298ab43d4a2f6d60972eef0b1d8e8529cf8a7e2b` |
| `jedi_central_spine_auditor_v2.json` | `deff9257dcbd55494c74a2ad47298d7c52e8291e9d467aceaa1da340b5b5fff3` |

### A.5.3 Roh-Nachweise, ODB-Backups & Referenz-Provenance

| Roh-Report / ODB-Checkpoint | SHA-256-Prüfsumme |
| :--- | :--- |
| `jedi_central_spine_jedi_central_spine_full.lyrdb` (Full-Chip DRC) | `47d2559d7076361554e5dee87b1ecc70c4127eb8f1ee2dcbbf5171992079fcc7` |
| `jedi_central_spine_netgen_comp.out` (Netgen 1.5.272 LVS) | `0c7053b5d6055c7d3d86ef6486db813a06713316d1a7d68fc3742d8311a5061a` |
| `jedi_central_spine_drt.rpt` (`0 Bytes`) | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `sync38_38a_spine_pnr.log` (`Stage 02t` Export) | `f1760e8c9f28799aaee62d90c2659e3335472facf18ef7135cfe7c055867aff6` |
| `sync38_38a_jedi_central_spine_sta_typ.log` | `b663bf8dd5d3ec8ae87e51ce8227cac3afa2c75c9eddc4db9f9ba909fa931ebd` |
| `sync38_38a_jedi_central_spine_sta_fast.log` | `a8ef17c52daac9a3aa6c39d9a0bec6672ea2abfb592923310bca3a76b604fd06` |
| `sync38_38a_jedi_central_spine_sta_slow.log` | `759baeb57778fb47fc97238a71d50112c52d5f6a23cbf31b42569bb69f2739bd` |
| `sync37r_jedi_coherence_tile_sta_typ.log` (V6.0 Gold Tile Ref) | `d8c206f9388bd4f12f6bae0c937f794811fe392d25ea6289b7646b694401f2c8` |
| `jedi_central_spine_38a_pnr.sdc` | `7a60c59c48ffcea2ddd562e8010dbb31415c89ef1361d87713172a7759a22711` |
| `jedi_central_spine_eco02w_clean_backup.odb` (`ECO02W` Clean) | `ea5abbb489bf1c3babd79a3a43bc518ed05ef5c19bbbc503cee4839e9ad05ab9` |
| `jedi_central_spine_eco02v_clean_backup.odb` (`ECO02V` Untouched) | `bf74e469221ddb758c02b00783fc26faa4beebf97ece8de09b044df02a820afc` |

---

## A.6 Unabhängige Verifikation & Falsifikation (`0`-Credit-Reproduktion)

```bash
# 1. Beide persistenten Gold-Archive (Linux ext4 & Windows NTFS) kryptographisch prüfen (75/75 OK):
(cd /home/nathalia/vmax_workspace/gold_archives/jedi_central_spine_modeB_100mhz_20261208 && sha256sum -c SHA256SUMS.txt)
(cd /mnt/c/Users/Uwe/.gemini/antigravity/scratch/vmax_gold_archives/jedi_central_spine_modeB_100mhz_20261208 && sha256sum -c SHA256SUMS.txt)

# 2. Controller- & Checkpoint-Status prüfen (12/12 Stages verifiziert, Zustand COMPLETED / IDLE):
/home/nathalia/chip_v7_38a.sh status

# 3. Vollständige Sentinel- & V7-Mode-B-Regressions-Suite inkl. Immutable-Silicon-Guard (15/15 PASS):
(cd /home/nathalia/vmax_workspace/repos/PQMS-SOVEREIGN-CORE-ANDROID-APP && \
  /home/nathalia/vmax_310/bin/pytest -v vmax_alpha/tests/test_telemetry_sentinel.py vmax_alpha/tests/test_rtl_v7_falcon_mode_b.py)
```
