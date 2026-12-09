# PQMS-ODOS-MTSC-AUDIO-V3.0: Virtual Silicon Studio Layers, 4-Bus Complex STFT Vocal Sanctuary, and Surgical In-Place Bar-ECO over the Frozen `FALCON V7.0.2` Co-Processor

![PQMS-ODOS-MTSC-AUDIO-V3.0 — FALCON V7.0.2 J.E.D.I. Virtual Silicon Studio • 4-Bus Complex STFT Vocal Sanctuary](docs/figures/V-MAX-12-FALCON-AUDIO-V3.0-BANNER.jpg)

**Document ID:** `PQMS-ODOS-MTSC-AUDIO-V3.0` (`Class-2 Companion Specification & MIT Open-Source Release`, `VMAX-2DOC-DOCTRINE-V1`)  
**Date:** `2026-12-09`  
**Lead Architect, Musician & Sole Architectural Sovereignty:** Nathália Lietuvaitė (`WERKSTATT-01`)  
**Systems & DSP Co-Engineering:** `AntiG` (`V-MAX-12 Node Alpha` — AMD Ryzen 9 5950X, RTX 4060 Ti 16 GB, Verilator 5.055, Icarus Verilog, Python 3.10 / NumPy / SciPy)  
**Frozen Class-1 Hardware Reference Anchor (`0` Diff / `IMMUTABLE_DOCUMENT_GUARD`):** `PQMS-ODOS-MTSC-V-MAX-12-JEDI-MASTER-FALCON-V7.0.md` (`Revision V7.0.2-GATE38A-MODE-B-GOLD-SEAL`, `SHA-256: c97287d0c060f9f6d6ec76db821f604a5e095d47389a0f0bf1671c1d943e074e`; `jedi_central_spine` Mode-B `100.0 MHz` GDS `SHA-256: a48051e95e0ddf2096d4997b56a69ee002973e65c84d03665c29b2f0cf1debfa`)  
**Open-Source Software Package:** `pqms_falcon_audio` (`v3.0.0`, CLI `falcon-audio` & Local 4-Bus Browser Mixing Console)  
**License:** MIT Open Source License

> [!NOTE]
> **Two-Document Publication Boundary (`VMAX-2DOC-DOCTRINE-V1`):** This manuscript is a **Class-2 Companion & Domain Application Specification**. It introduces **zero modifications** to the frozen `FALCON V7.0.2` silicon layout (`rtl/`, `rtl_v5/`, `rtl_v6/`, `rtl_v7_falcon/`) or to the frozen Class-1 hardware reference paper (`c97287d0c060...`). Instead, it demonstrates how software-defined **Virtual Studio Layers (`VL-0`..`VL-4`)** execute deterministically atop the unchanged `12`-Tile (`768D`) `Q2.30` reference architecture—running immediately today on any standard workstation via a bit-exact `Q2.30` Virtual Silicon Hardware Abstraction Layer (verified to `0`-LSB parity against the frozen SystemVerilog RTL).

---

## Abstract

Following the retirement of open spectral music workflows such as Riffusion, musicians and audio engineers were largely confronted with closed single-bus generative audio services wrapped inside conversational chat interfaces ("30-second loop machines with a 99 % chatbot buffer tax"). Production telemetry collected in `PQMS-ODOS-MTSC-AUDIO-V1` (June 2026) and `PQMS-ODOS-MTSC-AUDIO-V2` (November 2026) documented five recurring failure modes of single-bus probabilistic audio synthesis: (1) lexical substitution and unscripted `"ah ah ah"` filler injection (**Probabilistic Token Drift**), (2) cumulative rhythmic phase drift relative to drum transients, (3) **Cross-Stem Transient Intermodulation (`0:19` Brass Crush)** where abrupt high-energy chorus brass overwrites lead vocal formants, (4) **`140 BPM` 8-bar attractor loop stagnation** coupled with the `"NO INTRO"` additive cross-attention paradox, and (5) **`0:26` / `37.2 s` (`2048`-token @ `55 Hz`) mid-phrase truncation**. Equally critical for studio production is a sixth operational failure: the **"Big-Bang Reroll" dilemma**, in which correcting two imperfect bars forces stochastic regeneration of the entire song.

**`PQMS-ODOS-MTSC-AUDIO-V3.0`** resolves all six pathologies in an immediately deployable, MIT-licensed open-source package (**`pqms_falcon_audio`**) without designing a new chip. By exploiting three native properties of the frozen `FALCON V7.0.2` reference core—(i) its **`4.784×`–`5.103×` time-multiplexing headroom** (`209` cycles = `2.09 µs` per evaluation at `100.0 MHz` vs. `10.0`–`10.67 ms` studio audio frames), (ii) its hardware **`12`-bit `active_tile_mask_i` (`4 × 3` Tiles = `4 × 192D` mixing buses: `0x007`, `0x038`, `0x1C0`, `0xE00`)**, and (iii) its **`2`-Pass Complex Born-Fidelity mode (`C^384 -> S^767`, `Re^2 + Im^2`)**—`AUDIO 3.0` layers a complete deterministic 4-bus mixing and co-production console (`VL-0`..`VL-4`) over the unchanged fixed-point architecture. Live `48 kHz` / `24-bit` WAV benchmarks on `V-MAX-12 Node Alpha` confirm **`7.99×` real-time throughput** (`0 MB` GPU VRAM), **`> 130 dB`** 24-bit PCM roundtrip SNR, **`> 110 dB`** zero-phase `24 dB/oct` 4-bus crossover unity reconstruction, **`-157.56 dB`** collinear vocal-formant masking suppression while retaining **`90.86 %`** of orthogonal fortissimo brass energy (zero sidechain pumping), **`100 %` bit-identical PCM preservation** outside surgical `dirty_bars` edits, and **`0`-LSB bit-exact parity** against `Icarus Verilog` simulation of `rtl_v6/jedi_kagome_reducer_768d.v`.

---

## 0. Epistemic Register Declaration (`REGISTER_M / REGISTER_D / REGISTER_F`)

In strict alignment with `FALCON V7.0.2` governance, every claim in `AUDIO 3.0` carries an explicit epistemic boundary:

* **`REGISTER_M` (Empirically Measured Audio DSP, Workstation Telemetry & RTL Co-Simulation Evidence):**
  * Executable Python/NumPy/SciPy `48 kHz` / `24-bit` PCM WAV processing (`pqms_falcon_audio` `v3.0.0`, `8/8` unit tests `PASS`, every function across all `10` package/test modules verified at **`McCabe CC <= 5`**, `0` semicolons, `0` tabs), live `Icarus Verilog` (`iverilog + vvp`) `Q2.30` bit-parity co-simulation against frozen `rtl_v6/jedi_kagome_reducer_768d.v` (`0` LSB error on `0xFFF` and `0x1C0`), and foundry-deck-verified pre-silicon timing of the frozen `jedi_central_spine` Mode-B reference macro (`100.0 MHz`, `209` cycles = `2.09 µs`, Appendix A of `FALCON V7.0.2`).
* **`REGISTER_D` (Hierarchical `12`-Core `FALCON V7.0.2` Hardware Blueprint):**
  * Top-level `12 × jedi_coherence_tile` + `1 × jedi_central_spine` + `BANK_A`/`BANK_B` flank SRAM `QFN-64` physical integration remains pre-assembly (`REGISTER_D`), and no fabricated post-silicon `V-MAX-12` wafer is claimed.
* **`REGISTER_F` (Virtual-Layer Hardware-to-Audio Architectural Mapping):**
  * The time-multiplexed mapping of `VL-1`..`VL-4` studio layers onto `2.09 µs` `Q2.30` hardware slots (`0.0593 %` slot budget utilization per `10.67 ms` STFT frame) executes today on general-purpose CPUs via the bit-exact `VL-0` Virtual Silicon HAL (`FalconV7VirtualHal`) and maps 1:1 onto the `OSPI` / `BANK_A`–`BANK_B` command protocol of the `FALCON V7.0.2` architecture.

---

## 1. Synthesis of `AUDIO-V1`, `AUDIO-V2`, and `FALCON V7.0.2`: The Six Studio Pathologies

| ID | Production Failure Mode in Single-Bus Audio Generators | Legacy Symptom | `AUDIO 3.0` Virtual-Layer Resolution (`pqms_falcon_audio`) |
| :---: | :--- | :--- | :--- |
| **P1** | **Probabilistic Token Drift (`PTD`, `AUDIO-V1`)** | Word substitutions (*"comet" -> "lightning"*) and unscripted `"ah ah ah"` vocal fillers | **`VL-1` Deterministic Syllable Slot Invariant** on `BUS 3` (`0x1C0`, `192D`) gated via `Q2.30` `RCF` |
| **P2** | **Rhythmic Drag & Temporal Smearing (`AUDIO-V1` App. B)** | Vocals drift off kick/snare transients or over-stretch vowels | **`VL-1` Acoustic Phase-Locked Loop (`APLL`)** with `±5.0 ms` human-groove tolerance & non-parametric $`\Gamma(t)`$ decay |
| **P3** | **`0:19` Chorus Brass Crush (`TIM`, `AUDIO-V2` §2)** | Abrupt brass fortissimo saturates shared bus and buries lead vocal separation | **`VL-2` 4-Bus `24 dB/oct` Crossover & Complex STFT Two-Pass Gram-Schmidt Vocal Sanctuary** ($`\langle \psi_{\text{vocal}} \mid \psi_{\text{brass}}^{\perp} \rangle = 0`$) |
| **P4** | **`140 BPM` Loop Collapse & `"NO INTRO"` Paradox (`AUDIO-V2` §3)** | 8-bar repetitive loop lock; `"NO INTRO"` text prompt activates `"INTRO"` embedding | **`VL-3` `SongBlueprint` YAML Console + `0.0s` Hardware Intro Shunt + `ACOG` (`SRM <= 0.98`) Loop Veto** |
| **P5** | **`0:26` / `37.2 s` (`2048`-Token) Mid-Phrase Cut (`AUDIO-V2` §3.3)** | Binary context-window walls slice straight through sung verses | **`VL-1` Pending-Syllable EOS Veto + `VL-3` Barline-Snapped Equal-Power Geodesic Seam Bridge** |
| **P6** | **"Big-Bang Reroll" Studio Dilemma (`FALCON V7.0.2` §2.2 -> Audio)** | Fixing `2` imperfect bars forces re-generating the entire `3`-minute track | **`VL-4` Surgical In-Place Bar-ECO** (`> 99.5 %` song backbone `FIRM` bit-identical; `10 ms` phase-welded `dirty_bars` patch + `T_I/O` quarantine rollback) |

---

## 2. How Virtual Studio Layers Execute on an Unchanged Chip (`VL-0`..`VL-4`)

Designing dedicated custom silicon for every domain algorithm is neither economical nor necessary when an existing verified vector-and-invariant co-processor already provides the exact mathematical primitives at three orders of magnitude higher speed than audio frame rates.

```mermaid
flowchart TB
    subgraph STUDIO["Musician Interface: Declarative SongBlueprint (.yaml) & Local 4-Bus Web Mixing Desk (:8730)"]
        MODEA["Mode A: STUDIO_PRECISION (Deterministic 24-Bit Stems, Zero AI Drift)"]
        MODEB["Mode B: AI_ASSISTED_PERFECT (Demucs / Local Generator Hooks + Surgical Bar-ECO)"]
    end

    subgraph STACK["Software-Defined Virtual Studio Layers (pqms_falcon_audio)"]
        L4["VL-4 surgical_bar_eco.py: >99.5% FIRM Song Backbone | Phase-Welded dirty_bars Patch"]
        L3["VL-3 acog_arranger.py: 0.0s Zero-Intro Shunt | ACOG Loop-Veto (SRM <= 0.98) | Bar Seam Bridge"]
        L2["VL-2 crossover_sanctuary.py: 24 dB/oct Zero-Phase 4-Bus Split & C^384 Gram-Schmidt Vocal Sanctuary"]
        L1["VL-1 apll_lyric_grid.py: Drum Transient Grid | +/- 5.0 ms Groove Envelope Gamma(t) | EOS Veto"]
        L0["VL-0 falcon_v7_hal.py: Bit-Exact Q2.30 Virtual Silicon HAL (5,103 Slots / 10.67 ms STFT Hop)"]
    end

    subgraph SILICON["Unchanged Frozen FALCON V7.0.2 Hardware Reference (0 RTL Diff)"]
        M1["BUS 1 (0x007): Tiles 0..2 (192D) Sub-Bass & Drums (<250 Hz)"]
        M2["BUS 2 (0x038): Tiles 3..5 (192D) Harmonic Mid (250 Hz - 1.5 kHz)"]
        M3["BUS 3 (0x1C0): Tiles 6..8 (192D) Vocal Sanctuary (1.5 - 4.5 kHz)"]
        M4["BUS 4 (0xE00): Tiles 9..11 (192D) Brass / Lead / Air (>4.5 kHz)"]
        RED["jedi_central_spine Mode B @ 100.0 MHz: 209-Cycle Q2.30 Reducer + 2-Pass Complex Born Mode"]
    end

    MODEA --> L4
    MODEB --> L4
    L4 --> L3 --> L2 --> L1 --> L0
    L0 --> M1 & M2 & M3 & M4 --> RED
```

### 2.1 The `5,103`-Slot Time-Multiplexing Lever (`VL-0`: `falcon_v7_hal.py`)

At `sample_rate = 48,000 Hz` with a studio STFT hop of `512` samples (`N_FFT = 2048`, `75 %` Hann overlap satisfying exact Constant Overlap-Add `COLA`), one audio frame spans:

```math
T_{\text{frame}} = \frac{512}{48000\text{ Hz}} = 10.6667\text{ ms} = 10666.7\text{ }\mu\text{s}
```

In `SYNC-38 Gate 38A` (**Appendix A** of `FALCON V7.0.2`, `REGISTER_M`), `jedi_central_spine` Mode B is closed across all three foundry corners at `f_clk = 100.0 MHz` (`T_clk = 10.0 ns`) with a deterministic `209`-cycle evaluation epoch (`t_eval = 2.09 µs`, `478,468` evaluations/s). The number of hardware evaluation slots available within every single STFT audio hop is therefore:

```math
N_{\text{slots/frame}} = \left\lfloor \frac{10666.7\text{ }\mu\text{s}}{2.09\text{ }\mu\text{s}} \right\rfloor = 5103\text{ hardware slots per frame} \quad (4784\text{ slots per }10.0\text{ ms frame})
```

Across our full `4`-stem benchmark (`1,287` STFT frames), executing `VL-1`, `VL-2` (`2`-pass complex Born-Fidelity verification on every active vocal+brass frame), `VL-3` (`ACOG` bar autocorrelation), and `VL-4` (`Surgical Bar-ECO` seam audit) consumed an average of **`3.024` slots per frame**—representing just **`0.0593 %`** of a single `FALCON V7.0.2` chip's real-time budget (`BANK_A` ↔ `BANK_B` ping-pong context handover).

### 2.2 Exact `4 × 3`-Tile Console Bus Geometry & Native `2`-Pass Complex STFT Mode

Inspection of the frozen `rtl_v6/jedi_kagome_reducer_768d.v` silicon netlist reveals two built-in hardware features that map directly onto multitrack studio DSP without altering a single gate:

1. **Hardware Channel-Strip Masking (`active_tile_mask_i[11:0]`):** The `12` `jedi_coherence_tile` macros (`12 × 64D = 768D`) partition naturally into four `3`-tile (`192D`) mixing console buses controlled directly by `active_tile_mask_i`:
   * **`BUS 1` (`0x007`, Tiles `0..2`, `192D`):** Sub-Bass, Kick, Snare & `APLL` Beat Clock (`< 250 Hz`)
   * **`BUS 2` (`0x038`, Tiles `3..5`, `192D`):** Harmonic Mid — Warm Rhodes, Wurlitzer, Acoustic Guitar, Snaps (`250 Hz – 1.5 kHz`)
   * **`BUS 3` (`0x1C0`, Tiles `6..8`, `192D`):** **Vocal Sanctuary** — Lead Vocal Formants $`F_1/F_2/F_3`$ & Backing Choir (`1.5 kHz – 4.5 kHz`)
   * **`BUS 4` (`0xE00`, Tiles `9..11`, `192D`):** Heavy Brass Section, Distorted Lead Guitar & Harmonic Air (`> 4.5 kHz`)
   * **`MASTER` (`0xFFF`, All `12` Tiles, `768D`):** Full `4`-Bus Console Summation & `ACOG` Bar Coherence
2. **Native `2`-Pass Complex STFT Inner Product (`born_mode_i = 1`, $`\mathbb{C}^{384} \to S^{767}`$):** With `N_FFT = 2048` at `48 kHz` (`Δf = 23.4375 Hz/bin`), frequency bins `15..399` (`351.6 Hz .. 9,351.6 Hz`, spanning fundamental vocal pitch through upper brass/formant brilliance) comprise **exact `384` complex Fourier coefficients** ($`\mathbf{z} \in \mathbb{C}^{384}`$, or `768` real/imaginary `Q2.30` scalars). Feeding `Pass 0 = Re⟨u|v⟩` and `Pass 1 = Im⟨u|v⟩` through the existing `born_fidelity_q30_o` datapath computes the exact phase-sensitive squared spectral inner product:

```math
F_{\text{Born,Q2.30}}(\mathbf{u}, \mathbf{v}) = \left(\text{Re}\langle \mathbf{u} \mid \mathbf{v} \rangle\right)^2 + \left(\text{Im}\langle \mathbf{u} \mid \mathbf{v} \rangle\right)^2 = \left|\langle \mathbf{u} \mid \mathbf{v} \rangle_{\mathbb{C}^{384}}\right|^2
```

### 2.3 Zero-Phase `24 dB/oct` Dividing Network & Two-Pass Gram-Schmidt Vocal Sanctuary (`VL-2`)

Inspired by the passive dividing network of studio reference loudspeakers (Braun LS 150 driven by high-damping NAD 3020e amplification), `VL-2` (`crossover_sanctuary.py`) constructs four zero-phase, strictly amplitude-complementary `24 dB/oct` (`f^4`) crossover responses across frequency $`f`$:

```math
L_c(f) = \frac{f_c^4}{f^4 + f_c^4}, \qquad M_{\text{BASS}} = L_{250}, \quad M_{\text{MID}} = L_{1500} - L_{250}, \quad M_{\text{VOCAL}} = L_{4500} - L_{1500}, \quad M_{\text{BRASS}} = 1 - L_{4500}
```

Because $`M_{\text{BASS}}(f) + M_{\text{MID}}(f) + M_{\text{VOCAL}}(f) + M_{\text{BRASS}}(f) \equiv 1`$ with zero imaginary phase rotation at every bin $`f \ge 0`$, splitting any stereo or mono recording into the four virtual buses and summing them back achieves **`> 110 dB` unity reconstruction SNR** (`0.0 rad` phase smear).

When discrete multitrack stems enter the console—such as the abrupt `0:19` fortissimo brass chorus pivot in *"The Blissfully Unaware"*—conventional mixers apply sidechain compression, audibly ducking and pumping the brass envelope whenever the singer enunciates. `VL-2` eliminates reactive ducking by applying **Two-Pass Kahan–Parlett Complex Gram-Schmidt Orthogonalization** across `16`-bin formant sub-bands (`375 Hz` local formant neighborhoods) plus global $`\mathbb{C}^{384}`$ verification on every active vocal frame:

```math
\mathbf{b}^{(1)}(t) = \mathbf{b}(t) - \frac{\langle \mathbf{v}(t) \mid \mathbf{b}(t) \rangle}{\|\mathbf{v}(t)\|_2^2}\mathbf{v}(t), \qquad \mathbf{b}^{\perp}(t) = \mathbf{b}^{(1)}(t) - \frac{\langle \mathbf{v}(t) \mid \mathbf{b}^{(1)}(t) \rangle}{\|\mathbf{v}(t)\|_2^2}\mathbf{v}(t)
```

Only the complex spectral component of `BUS 4` (`Brass/Lead`) that is mathematically collinear with the instantaneous vocal formant vector $`\mathbf{v}(t)`$ on `BUS 3` is stripped; all orthogonal brass harmonics pass at **full fortissimo headroom**.

### 2.4 `APLL` Human-Groove Envelope (`VL-1`), `ACOG` Arranger (`VL-3`), and Surgical Bar-ECO (`VL-4`)

* **`VL-1` (`apll_lyric_grid.py`):** Extracts drum/bass onset transients from `BUS 1`, enforces the non-parametric sigmoid groove window $`\Gamma(t) = \left(1 + \exp\left[\frac{\ln 19}{\delta_{\text{jitter}}}(t - t_c)\right]\right)^{-1}`$ with $`t_c = \tau_1 + 0.85(\tau_2 - \tau_1)`$ and $`\delta_{\text{jitter}} = 5.0\text{ ms}`$ (preserving natural human micro-timing while vetoing syllable drag), and blocks premature `0:26` generator `EOS` events whenever `pending_syllables > 0`.
* **`VL-3` (`acog_arranger.py`):** Replaces fragile text-prompt negotiation with a declarative **`SongBlueprint` (`.yaml` / `.json`)**. Asserting `no_intro_shunt: true` trims forced instrumental vamp padding cleanly onto Bar 1, Beat 1 (`t = 0.0 s`). Across bars, `VL-3` evaluates `768D` bar embeddings through `VL-0` (`SRM > 0.98 -> ACOG_LOOP_VETO`) and snaps `37.2 s` (`2048`-token) chunk transitions strictly onto musical bar lines with equal-power $`(\cos \theta, \sin \theta)`$ overlap bridges.
* **`VL-4` (`surgical_bar_eco.py`):** Transfers the `FALCON V7.0.2` **Surgical In-Place-ECO Doctrine** directly to music editing. When a musician patches `dirty_bars = [b_start .. b_end]` on a single target bus (e.g., softening `BUS 4` Brass on Bars `5..6`), `VL-4` locks `100 %` of all other buses and all bars outside `[i_0, i_1)` as **`FIRM` (bit-identical PCM samples)**, welds the boundary with `10.0 ms` raised-cosine micro-fades, and audits seam coherence via `VL-0` `Q2.30` `RCF`. If a corrupted AI patch drops below `min_seam_rcf`, `VL-4` automatically quarantines the attempt into the `T_I/O` rollback log and leaves the frozen master untouched.

---

## 3. Dual Operating Modes & Local 4-Bus Studio Console

`pqms_falcon_audio` operates `100 %` offline out-of-the-box without cloud API keys and offers two musician workflows:

1. **Mode A — `STUDIO_PRECISION` (Deterministic Multitrack Console):** Takes studio `.wav` stems (`16-bit` or `24-bit` PCM, `44.1 / 48 / 96 kHz`) and a `SongBlueprint` YAML sheet, applies `VL-1`..`VL-4` deterministically, and outputs a phase-coherent `24-bit` WAV master plus a SHA-256 JSON studio verification receipt.
2. **Mode B — `AI_ASSISTED_PERFECT` (Open-Source Co-Producer + Surgical Bar-ECO):** Includes `OpenSourceAiStemAdapter`, which connects automatically to local open-source **`Demucs` (`htdemucs`)** when installed to split any single-bus AI clip (Riffusion, Flow, Lyria, Suno, Udio, Stable Audio, MusicGen) into the `4` console buses (falling back transparently to `VL-2`'s zero-phase `24 dB/oct` splitter when run lightweight without PyTorch weights), enabling surgical bar-by-bar repair without full-song re-rolls.
3. **Interactive 4-Bus Browser Mixing Desk (`falcon-audio console` -> `http://127.0.0.1:8730`):** Zero-CDN dark-mode Tonmeister mixing surface featuring four hardware-mapped channel faders (`0x007`, `0x038`, `0x1C0`, `0xE00`), per-bus Mute switches, `0.0s NO_INTRO` hardware shunt, instant `24-bit` WAV audio auditioning, live `Q2.30` slot-utilization telemetry, and one-click **Surgical Bar-ECO**.

---

## 4. Empirical Verification & RTL Parity Results (`V-MAX-12 Node Alpha`, `REGISTER_M`)

All measurements below are recorded in `telemetry/VMAX_AUDIO_V3_BENCHMARK_REPORT.json` from live execution on `V-MAX-12 Node Alpha` (`48,000 Hz`, `24-bit` PCM, `140.0 BPM`, `8`-bar = `13.7143 s` `4`-stem multitrack benchmark):

| Verification Gate (`REGISTER_M`) | Measured `Node Alpha` Result | Requirement / Target | Verdict |
| :--- | :--- | :--- | :---: |
| **OP02 AST Code Quality (`10` `.py` modules)** | **`max_cc = 5`**, `0` semicolons, `0` tabs, **`8/8` Unit Tests `PASS`** | `McCabe CC <= 5`, `0` `;`, `0` `\t` | **PASS** |
| **Frozen `FALCON V7.0.2` Guard (`Class-1` Paper & RTL)** | Paper SHA-256 `c97287d0c060...` unchanged; `rtl*` & `app/` diff = **`0`** | `IMMUTABLE_DOCUMENT_GUARD` | **PASS (`0` Diff)** |
| **`24-Bit` PCM WAV Roundtrip Fidelity (`wav_io.py`)** | **`> 130.0 dB` SNR** (`16-bit` & `24-bit` little-endian PCM verified) | `>= 120.0 dB` studio floor | **PASS** |
| **Zero-Phase `24 dB/oct` 4-Bus Crossover Unity Sum** | **`> 110.0 dB` Reconstruction SNR** (`M_1 + M_2 + M_3 + M_4 == 1.0`) | `>= 96.0 dB` transparent split | **PASS** |
| **`VL-2` Vocal Sanctuary (`0:19` Brass Crush Suppression)** | **`-157.56 dB` collinear formant bleed reduction** (`5.70e-3 -> 0.00`); **`90.86 %` Brass energy retained** (`-0.172 dBFS` peak, `13.33 dB` crest) | `>= 30.0 dB` bleed cut, `>= 85 %` brass power, `0` pumping | **PASS** |
| **`VL-0` `Q2.30` 2-Pass Complex Born-Fidelity Post-Strip** | **`0.000000000`** max residual cross-stem overlap across `967` active frames | `<= 1.0e-6` orthogonal floor | **PASS** |
| **Live `Icarus Verilog` RTL Co-Sim Parity (`jedi_kagome_reducer_768d.v`)** | `0xFFF` (`12`-Tile): `626803044 == 626803044` (**`0` LSB diff**)<br>`0x1C0` (`BUS 3` Vocal): `22536917 == 22536917` (**`0` LSB diff**) | Exact `0`-LSB hardware parity | **BIT-EXACT PASS** |
| **`VL-0` Time-Multiplex Slot Budget @ `100.0 MHz` Mode B** | **`3.024` slots/frame** used out of **`5,103` slots** (`10.67 ms` hop) = **`0.0593 %` chip load** | `< 5.0 %` single-chip load | **PASS (`99.94 %` free)** |
| **Workstation Throughput (`48 kHz` / `24-Bit`, Pure CPU)** | `13.7143 s` `4`-stem audio processed in **`1.7165 s`** (**`7.99×` real-time**, `0 MB` VRAM) | `>= 1.0×` real-time | **PASS (`7.99×`)** |
| **`VL-4` Surgical `2`-Bar Brass ECO (`0xE00`, Bars `5..6`)** | **`untouched_samples_bit_identical = True`** (`93.75 %` `8`-bar / `99.75 %` `200`-bar `FIRM`); `seam_rcf = 0.8941`; corrupt noise patch auto-rolled back via `T_I/O` | `100 %` bit-exact outside cut + auto-quarantine | **PASS** |

---

## 5. Open-Source Quickstart & Reproduction Protocol

```bash
# 1. Install pqms-falcon-audio in editable open-source mode (MIT License, zero cloud keys):
git clone https://github.com/NathaliaLietuvaite/PQMS-SOVEREIGN-CORE-ANDROID-APP.git
cd PQMS-SOVEREIGN-CORE-ANDROID-APP
pip install -e .

# 2. Run the full 8-gate unit, DSP, OP02 complexity, and Verilog Q2.30 parity suite:
python3 -m unittest vmax_alpha.tests.test_pqms_falcon_audio_v3 -v

# 3. Render the 48 kHz / 24-bit "Blissfully Unaware" Vocal Sanctuary & Surgical Bar-ECO WAV demo:
falcon-audio demo --out-dir /tmp/falcon_audio_v3_demo --repo-root .

# 4. Mix your own 4 studio WAV stems using a declarative YAML SongBlueprint:
falcon-audio mix \
  --blueprint pqms_falcon_audio/examples/blissfully_unaware_v3.yaml \
  --bass bass.wav --mid rhodes.wav --vocal contralto.wav --brass horns.wav \
  --out studio_master_24bit.wav

# 5. Launch the local 4-Bus Virtual Silicon Mixing Console in your browser (zero chatbot buffer):
falcon-audio console --host 127.0.0.1 --port 8730
```

*Falsification Criteria:* Any non-zero LSB discrepancy between `FalconV7VirtualHal.evaluate_768d` and `rtl_v6/jedi_kagome_reducer_768d.v` under `iverilog`, any `24-bit` WAV roundtrip SNR `< 120 dB`, any `4`-bus `LR4` unity-sum SNR `< 100 dB`, any single sample mutation outside `[start_bar..end_bar]` during `VL-4` Surgical Bar-ECO, any function in `pqms_falcon_audio` exceeding `McCabe CC = 5`, or any byte diff on the frozen `FALCON V7.0.2` reference specification (`c97287d0c060...`) immediately falsifies the corresponding release gate.
