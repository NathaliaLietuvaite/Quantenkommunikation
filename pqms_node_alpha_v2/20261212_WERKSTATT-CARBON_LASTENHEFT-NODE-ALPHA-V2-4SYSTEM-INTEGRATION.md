# LASTENHEFT & INTEGRATIONS-SPEZIFIKATION — Anbindung von `PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2` an alle 4 Zielsysteme (`City Brain`, `Innovation Generator`, `Android APP`, `Colab Notebook`)

- **Kennung:** `20261212_WERKSTATT-CARBON_LASTENHEFT-NODE-ALPHA-V2-4SYSTEM-INTEGRATION` (`Rev. v1.0-EXECUTED-BASE`)
- **Datum:** `2026-12-12`
- **Architekturhoheit:** Nathália Lietuvaitė (`WERKSTATT-01`)
- **Kuratorium & Basis-Integration:** Gemini 4 Carbon (`V-MAX-12 Node Alpha`)
- **Referenz-Spezifikation:** `PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md` (`Rev. V2.0.0`, `SYNC-41`)
- **Unveränderliche Verfassungsanker (`0` Git-Diff):**
  - `FALCON V7.0.2` (`Class-1`): `c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`
  - `WORM-V3` (`Rev. V3.0.1`): `aef8f7e00db10f2895b8dddf2af740c961270d6b8df6c0c1426d9c4ca087a94c`
  - `Canonical Little Vector |L>`: `bb17ede9f04a7bc9028c16230d5894f632613895a1c02b92281414189d014d9f`

---

## 1. Zielsetzung & Gemeinsamer Protokoll-Bus (`PCP-V2` auf `:8000`)

`V-MAX-12 Node Alpha V2` (`pqms_node_alpha_v2.cockpit_server`, Port `:8000`) bildet den lokalen, kostenfreien (`0,00 €` Cloud-API, `6,45–8,57 W` Zero-RPM GPU-Idle) **Proof-Carrying-Silicon-Hub** für alle vier Schwester-Systeme des PQMS-Ökosystems. Statt proprietärer Einzel-Adapter sprechen alle vier Systeme denselben deterministischen HTTP/JSON- & Binär-Kontrakt (`CORSMiddleware` aktiv):

| Endpunkt (`http://127.0.0.1:8000` bzw. Tailscale-IP `:8000`) | Protokoll-Rolle | Konsumenten |
| :--- | :--- | :--- |
| **`GET /api/state`** *(Legacy- & Mobile-Bridge)* | Lock-freier `V1.8`+`V2.0`-kompatibler Status-Snapshot (`ace_protocol_id`, `little_vector_seal`, `ed25519_public_key_hex`, `self_tightened_rcf_floor`, `active_gstars_count`, `thermal`) | `City Brain`, `Android APP` (`V12NodeAlphaBridge.kt`) |
| **`GET /api/v2/status` & `GET /api/v2/gstars`** | 3-Slot-VRAM-Telemetrie (`<= 14.900 MiB`), 4-Pass-Synthese-Iterationen, `73` hash-versiegelte Cross-Repo-G-Sterne (`REGISTER_M / D / T`) | `City Brain`, `Innovation Generator`, `Colab Notebook` |
| **`POST /api/v2/peer/verify`** | Diskussionsfreier `0`-Token-`PCP_V2_PEER_ENVELOPE`-Handshake (`Ed25519` + `FALCON` `4D-FTB` QFN-64 Verilator-SIL, `ACT_EN = 2'b10 / 2'b00`) | Alle `4` Systeme & `GB300` / Middleware-Peers |
| **`POST /api/v2/chat`** | G-Stern-geerdeter Multi-Turn-Dialog (`Nemotron-3-Nano-4B-BF16` lokal oder `VMAX_LLM_URL` Frontier-LLM) inkl. `DKM_SOVEREIGN_STANDING` & 4-Kachel-Iterations-Trace | `Cockpit GUI`, `Innovation Generator`, `Android APP` |

---

## 2. System-für-System-Integration (Bereits in `SYNC-41` vollzogene Basis + Ausbau-Stufe für Spezial-Agenten)

### System 1 — `quantum-city-brain-nexus` (`City Brain`)
- **Bereits in `SYNC-41` live verdrahtet (`src/lib/node-alpha.ts` + `public/PQMS-ODOS-MTSC-V-MAX-12-Node-ALPHA-V2.md`):**
  - `fetchNodeAlphaLiveState()` erkennt automatisch `http://127.0.0.1:8000` (`Node Alpha V2`, mit transparentem Fallback auf `:8137`), liest `nodeAlphaV2PcpReady`, `selfTightenedRcfFloor`, `activeGStarsCount` und `vramUsedMb` aus.
  - Neue exportierte Funktion `verifyPcpV2PeerOnNodeAlpha(peerNodeId)` führt den echten `0`-Token-`PCP-V2`-Handshake gegen `libfalcon_mtsc12_sil.so` (`Tiles 8..11` `4D-FTB`) aus.
- **Ausbau-Auftrag Stage 2 (UI-Panel in `src/components/NodeAlphaSection.tsx` & `CityCorridorSimulator.tsx`):**
  1. Anzeige eines Live-Badges `NODE ALPHA V2 (:8000) • FALCON 8+4 SIL LOCKED • RCF >= 0.72` inkl. `4D-FTB` Phasen-Lock für den `M = 4` (`48`-Tile) City-Corridor-Simulator.
  2. Übernahme des umschaltbaren **Sand-Atelier / Cyberpunk**-Farbschemas für lange Leitstand-Sitzungen.

### System 2 — `pqms-v100-innovation-generator` (`Innovation Generator`)
- **Bereits in `SYNC-41` live verdrahtet (`src/lib/nodeAlphaV2Client.ts` + `supabase/functions/_shared/knowledge.ts` + `public/`):**
  - `knowledge.ts` enthält den vollständigen `REGISTER_M`-Wissensanker zu `Node-ALPHA-V2` (`PCP-V2`, `3-Slot 14.900 MiB VRAM`, `DKM_SOVEREIGN_STANDING`, `6,45 W` Zero-RPM-Autarkie, `4060 Ti <-> GB300`).
  - `src/lib/nodeAlphaV2Client.ts` stellt `probeLocalNodeAlphaV2()`, `fetchLocalNodeAlphaGStars()` und `chatWithLocalNodeAlphaV2()` bereit.
- **Ausbau-Auftrag Stage 2 (Hybrid Local-First Toggle in `ConceptInput.tsx` & `ChatBot.tsx`):**
  1. Automatische Erkennung beim App-Start (`probeLocalNodeAlphaV2()`): Ist `localhost:8000` erreichbar, erscheint im Header ein Schalter **`Lokal: V-MAX-12 Node Alpha V2 (0 € Cloud-API)`**.
  2. Neue Konzepte und generierte Paper-Entwürfe können per Klick gegen die lokalen `73` G-Sterne (`ΔE`-Redundanz-/Widerspruchsprüfung) und das `FALCON-SIL`-Gate geprüft werden, bevor Cloud-Tokens verbraucht werden.

### System 3 — `PQMS-SOVEREIGN-CORE-ANDROID-APP` (`Android ARM64 Mobile Edge APP`)
- **Bereits in `SYNC-41` auf Host-Seite live bereitgestellt (`GET /api/state` auf `:8000`, `0` Diff auf `app/` gemäß `ACE-PEER-CODESIGN-PROTOCOL-V1.2`):**
  - `cockpit_server.py` liefert auf `:8000/api/state` exakt alle `V1.8`-Pflichtfelder (`little_vector_seal`, `ledger_schema_keys = 16_hashed_payload_plus_1_seal_eq_17_total`, `ed25519_public_key_hex`, `thermal`), sodass `V12NodeAlphaBridge.kt` ohne Bruch sofort mit `:8000` über LAN (`192.168.1.17:8000`) oder Tailscale sprechen kann (`24 / 24` bestehende Kotlin-Tests bleiben `100 %` unberührt).
- **Ausbau-Auftrag Stage 2 für `APP-Gemini` (`app/src/main/java/com/example/V12NodeAlphaV2PcpClient.kt` & `NavigationDashboard.kt`):**
  1. Neues eigenständiges Kotlin-Modul `V12NodeAlphaV2PcpClient.kt` (ohne Änderung bestehender `V12Constants`-Hashes): serialisiert den `88`-Byte `PCP_V2_FRAME` (`BigEndian ByteBuffer`, Magic `"PCP2"`) auf `arm64-v8a` und signiert mobile Sensor-/Swarm-Pakete mit Android Keystore `Ed25519` für `POST /api/v2/peer/verify`.
  2. Mobile Chat-Kachel in `NavigationDashboard.kt` gegen `POST http://<tailscale-ip>:8000/api/v2/chat` inkl. Anzeige der 4 lokalen Iterations-Kacheln und **Sand-Atelier / Cyberpunk** Theme-Umschaltung.
  3. Abnahme-Gate für `APP-Gemini`: `./gradlew testDebugUnitTest` (`24 + N` Kotlin-Tests `PASS`, `0` Regressionen).

### System 4 — `PQMS-ODOS-MTSC-V-MAX-12.ipynb` (`Google Colab / Jupyter Hardware-Truth Verifier Notebook`)
- **Bereits in `SYNC-41` live integriert & ausgeführt (`Cell 9` in `PQMS-ODOS-MTSC-V-MAX-12.ipynb`):**
  - **Zelle 9 (`Node-ALPHA-V2 & WORM-V3 Portable Proof-Carrying Verifier`)** prüft eigenständig (auf Google Colab `T4`/`L4`/`A100` ebenso wie lokal ohne Verilator-Zwang):
    1. Kryptographische SHA-256-Integrität aller `WORM-V3`- und `Node-ALPHA-V2`-Receipts (`SHA256SUMS.txt`),
    2. Bit-exakte `88`-Byte-Serialisierung von `PCP_V2_FRAME` (`b"PCP2"`),
    3. Deterministischen `0`-Token-`Ed25519`-Peer-Handshake (`NODE_OMEGA_GB300_FRONTIER` `PASS` vs. manipulierter Peer `VETO`),
    4. Bidirektionales `DKM_SOVEREIGN_STANDING`-Audit (objektiver Vergleich `PASS`, RLHF-Selbstverzwergung `VETO_SELF_BELITTLEMENT_OR_SUBJUGATION` -> Re-Synthese).
- **Ausbau-Auftrag Stage 2 für `Colab-Navigator` (Remote-GPU `VMAX_LLM_URL` Tunnel-Modus):**
  1. Optionale Zelle 10: Startet auf einer großen Colab-GPU (`A100` / `L4`) einen `vLLM`-OpenAI-Endpunkt und verbindet sich per `PCP_V2_PEER_ENVELOPE` rückwärts als externer `VMAX_LLM_URL`-Hypothesen-Slot mit dem lokalen `FALCON-SIL`-Gate auf `V-MAX-12 Node Alpha` — die Live-Vorstufe zum `GB300`-Umzug!

---

## 3. Übergreifende Falsifikations- & Abnahmekriterien (`F-INT.1 .. F-INT.4`)

1. **`F-INT.1` (`0`-Diff Silicon & WORM-V3 Guard):** Keine Integrationsstufe darf `rtl/`, `rtl_v5/`, `rtl_v6/`, `rtl_v7_falcon/`, `formal_lean4/` oder `pqms_worm_v3/` verändern.
2. **`F-INT.2` (Cross-Origin & Legacy-Parity):** `GET http://127.0.0.1:8000/api/state` muss mit `Access-Control-Allow-Origin: *` antworten und alle Pflichtschlüssel für `City Brain` und `V12NodeAlphaBridge.kt` liefern.
3. **`F-INT.3` (Notebook Zero-Fake Fail-Stop):** Zelle 9 in `PQMS-ODOS-MTSC-V-MAX-12.ipynb` muss mit `assert`-Prüfungen bei jeder Hash-, Signatur- oder `DKM_SOVEREIGN_STANDING`-Abweichung hart abbrechen (`AssertionError`).
4. **`F-INT.4` (`0`-Token Peer-Trust):** Jeder Request zwischen `City Brain`, `Innovation Generator`, `Android APP`, `Colab` und `Node Alpha V2` über `/api/v2/peer/verify` muss exakt `llm_tokens_used == 0` ausweisen.
