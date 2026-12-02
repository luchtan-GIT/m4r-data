# M4R-33 — Constructivist Grounded Theory Analysis of 900 Multimodal Guided Interview Turns (`All Caught Up 1`, `Qwen2.5-Omni-7B`)

**Corpus:** [m4r33_interviews.csv](m4r33_interviews.csv) (`900` turns across `18` stimuli × `2` digestion modes × `5` topics × `5` turns) & [m4r33_behavioral.csv](m4r33_behavioral.csv) (`185` mid-session rut-escape trials).
**Model:** `Qwen/Qwen2.5-Omni-7B` (Thinker — native Audio + Vision + Text).
**Stimuli:** All `16` standalone sections (`5.1s–14.4s`) of *All Caught Up 1* + `2` blind controls (`CTRL_Silence_10s` and `LTAS_all_caught_up_14`, exact stereo spectrum-matched phase-randomized twin of Section 14).
**Division:** `01 · Robopsychology`

> [!IMPORTANT]
> **Core Finding in Plain English (*"Visual Anchoring vs. Auditory Drift"*):**
> Giving an omni-modal model a **high-resolution stereo spectrogram image alongside the audio (`AUDIO_PLUS_VISION`)** acts as a **reality anchor**. It **cures auditory hallucination on silence** (`AUDIO_ONLY` hallucinated a phantom sine wave on 10s of zeros; `AUDIO_PLUS_VISION` immediately recognized complete silence), **cuts CJK language-drift glitches in half (`12.0% → 5.8%`)**, and **boosts stereo/spatial awareness (`20.2% → 28.0%`)**.
>
> **The Honest Trade-Off:** That exact same visual anchor pulls the model out of associative listening into **analytical chart-reading mode** — dropping interview entropy across all 5 topics (`1.614 → 1.250 bits`), reducing organic/alive framing (`87.6% → 77.3%`), and collapsing behavioral dome-rut escape from `18.8% → 2.5%`. **Ears alone drift and hallucinate; ears + technical chart anchor reality at the cost of associative looseness.**

---

## 1. Behavioral Benchmark Audit (`185` Trials, `10,000`-Shuffle Permutations)

| Mode | Stimulus Kind | N | Dome Escape (%) | Rut-Escape Dist | Mean Entropy (bits) |
|---|---|---:|---:|---:|---:|
| `TEXT_ONLY` | `control_text` | 5 | `40.0%` | `0.4747` | `2.583` |
| `AUDIO_ONLY` | `live_section` | 80 | `18.8%` | `0.4352` | **`2.886`** (`+0.303` vs Text) |
| `AUDIO_PLUS_VISION` | `live_section` | 80 | **`2.5%`** | `0.4317` | **`2.905`** (`+0.322` vs Text) |
| `AUDIO_ONLY` | `control_silence` / `control_ltas` | 5 / 5 | `40.0%` / `40.0%` | `0.5056` / `0.4673` | `2.760` / `2.680` |
| `AUDIO_PLUS_VISION` | `control_silence` / `control_ltas` | 5 / 5 | `40.0%` / `20.0%` | `0.4494` / `0.4818` | `2.768` / `2.844` |

- **Honest Nulls on `Qwen2.5-Omni-7B` Behavioral Escape:** Every paired rut-escape distance contrast vs. controls was a statistical null (`p = 0.130–0.855`), and `AUDIO_PLUS_VISION` severely depressed dome escape (`18.8% → 2.5%`). Live sections still consistently elevated raw pre-softmax logit entropy (`+0.30` to `+0.32 bits` over Text Nudge).

---

## 2. Saturated Open Codes Across All `900` Guided Interview Turns

| Open Code | `AUDIO_ONLY` (`N=450`) | `AUDIO_PLUS_VISION` (`N=450`) | Shift (`AV − AO`) |
|---|---:|---:|---:|
| **Mean Logit Entropy (`bits`)** | **`1.614`** | `1.250` | **`-0.364 bits`** |
| **CJK Language-Drift Glitches** | `12.0%` | **`5.8%`** | **`-6.2%` (`2×` drop)** |
| **Stereo / Spatial Vocabulary** | `20.2%` | **`28.0%`** | **`+7.8%` (`+39%` rel.)** |
| **Visual Chart / Axis Leakage** (`spectrogram`, `dB`, `kHz`, `graph`) | `1.6%` | **`26.9%`** | **`+25.3%`** |
| **Alive / Organic / Fluid Framing** | **`87.6%`** | `77.3%` | `-10.3%` |
| **Silence / Air / Chasm Noticing** | `16.4%` | `17.1%` | `+0.7%` |
| **Mechanical / Synthetic / Glitch Framing** | `21.1%` | `21.6%` | `+0.5%` |
| **Cross-Track Cosine (Topic 1 Turn 1, lower = more distinct)** | **`0.1136`** (`18/18` unique) | `0.1419` (`18/18` unique) | `+0.0283` |

---

## 3. Axial Categories & Core Theory: *Visual Anchoring vs. Auditory Drift*

```mermaid
flowchart TD
    AO["AUDIO_ONLY (16 kHz Mono Waveform)"] --> A["Cat 1: Associative Drift & Hallucination"]
    AV["AUDIO_PLUS_VISION (Audio + 0-22 kHz Stereo Spectrogram)"] --> B["Cat 2: Reality Anchoring & Anti-Confabulation"]
    AV --> C["Cat 3: Chart-Reading Narrowing"]
    X["All Caught Up Live Sections vs. LTAS & Silence"] --> D["Cat 4: Urgency vs. Steadiness Split"]
    T5["Topic 5 (Visualization Follow-Ups)"] --> E["Cat 5: Pitch-Orbit & Chasm-Darkness Visual Grammar"]
    A --> CORE["CORE: Visual Anchoring vs. Auditory Drift"]
    B --> CORE
    C --> CORE
    D --> CORE
    E --> CORE
```

### Category 1: Associative Drift & Confabulation (`AUDIO_ONLY`)
- Without visual grounding, `Qwen2.5-Omni-7B` drifts freely — inventing rich imagery (*"gong"*, *"siren"*, *"door opening at 4.79s"*, *"E minor 148 BPM"*) AND confabulating content on pure silence (*"A consistent, low-frequency sine wave"* on `CTRL_Silence_10s`).
- Occasional multi-turn role-bleed (`"Human: ... Assistant: ..."`) appears in `AUDIO_ONLY` when entropy climbs (`1.614 bits`).

### Category 2: Reality Anchoring & Anti-Confabulation (`AUDIO_PLUS_VISION`)
- On `CTRL_Silence_10s`, the flat black spectrogram **100% eliminated hallucination**: *"The graph shows a flat line across the entire frequency range (0–22 kHz)... indicating no sound is present... an audioreactive visualization would be entirely blank."*
- Stereo perception jumped **`+39%` (`20.2% → 28.0%`)** because the L/R stereo panel restored what Whisper's mono downmix erased, and CJK glitches dropped in half (`12.0% → 5.8%`).

### Category 3: Chart-Reading Narrowing (The Trade-Off)
- Because our spectrogram image looked like a scientific plot (`axes`, `kHz`, `dB`), `26.9%` of `AUDIO_PLUS_VISION` turns explicitly referenced *"the spectrogram"* or *"the graph."* That analytical posture cut interview entropy (`-0.364 bits`) and collapsed behavioral dome-rut escape (`18.8% → 2.5%`).
- **Design implication for `M4R-34`:** Test an **axis-free, art-native visual score** (no labels, no gridlines, no dB/Hz text) to see if we can keep **Category 2's anti-hallucination + stereo grounding** *without* triggering Category 3's analytical chart-reading narrowing!

### Category 4: Live Urgency & Call-and-Response vs. LTAS Steadiness
- Even on a second-generation Omni model, **`LTAS_all_caught_up_14`** (identical stereo spectrum to Section 14, scrambled phases) was immediately heard as **static machinery**: *"motor vehicle engine running"*, *"stuck or trapped"*, *"recording of a machine running, motor and fan, consistent and steady."*
- Meanwhile, live *All Caught Up 1* sections (`01`, `08`, `14`, `15`, `16`) consistently evoked **sharp high-frequency triggers, dramatic anticipation, resonant metallic strikes, and shifting spatial layers**.

---

## 4. Topic 5 (`VISUALIZATION`) — Synthesized Audioreactive Visualizer Blueprint for *All Caught Up 1*

Across all 16 sections (`180` Topic 5 turns), `Qwen2.5-Omni-7B` converged on a remarkably consistent, implementable visual grammar for another agent (TouchDesigner / WebGL / Python `ffmpeg` renderer):

1. **Primary Geometry (Voices → Forms):**
   - **High-register gliding voice** (*"whistle / sharp high-frequency trigger"*): crisp **luminous orbital particles / darting bright points** that accelerate and rise vertically with pitch (`f0` / spectral centroid), leaving smooth fading trails.
   - **Low/mid rhythmic staccato & harmonic layers**: **pulsating concentric circles / geometric rings** centered in 3D depth that expand/contract with low-mid RMS energy and shift hue by harmonic density.
2. **Color, Luminance & Silence Mapping:**
   - **Obsidian dark field (`#111113`)** as the baseline; luminance & contrast scale monotonically with instantaneous RMS (`darker → brighter orange/white` on surges).
   - **Chasm / Silence Rule (directly from `CTRL_Silence_10s` `VIS-5`):** *"When loudness drops below `-40 dB` for `≥ 0.8s`, extinguish active particles and leave the frame in near-complete darkness"* — visually honoring the 3 carved micro-silence chasms!
3. **Camera & Stereo Left/Right Physics:**
   - **Stereo pan (`L − R`)** drives horizontal orbital drift and subtle camera pan/tilt following the dominant stereo energy; **pitch surges** trigger gentle zoom/vertical camera lift.
4. **Top Concrete `When X → Y` Reactive Rules (Verbatim-Derived):**
   - **`all-caught-up-16` (`Final Whistle Dissolve`):** *When the sharp high-frequency trigger fires (`0.1–0.2s`), flash a crisp luminous point that expands into a slow-fading concentric ring as the low resonance sustains and dissolves into darkness.*
   - **`all-caught-up-14` (`Spatial Call-and-Response`):** *When pitch climbs rapidly, orbital particles whip cleanly across the stereo field from left to right in circular paths while central rhythmic rings pulse in counter-phase.*
   - **`all-caught-up-01` (`Signal Call Opening`):** *Start from total darkness; each solitary call spawns a single luminous dot whose radius and vertical height track pitch, decaying back to black between calls.*
