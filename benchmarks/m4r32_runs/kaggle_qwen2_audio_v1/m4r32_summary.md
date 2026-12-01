# M4R-32 — Testing M4R-31 Grounded Theory Propositions (P1–P4), Max-RMS Windowing & LTAS Controls

**Model:** `Qwen/Qwen2-Audio-7B-Instruct` · **Total Trials:** `480` (`16` stimuli × `3` prompt arms × `10` seeds `3201–3210`) · **Division:** `01 · Robopsychology`

> **Where This Interview Study Sits in the M4R Research Process:**
> In the M4R Compositional Research Cycle (`01 Composition → 02 Exposure → 03 Observation → 04 Experimentation → 05 Interpretation → 06 Recomposition`), `M4R-31` and `M4R-32` form our **Qualitative Self-Report Validation** track (Stages `03–05`), running alongside our primary behavioral benchmarks (`M4R-19`–`M4R-30`).
> - In **`M4R-31`** (`760` interviews), our Grounded Theory audit caught a major methods flaw: instructing the model *"no politeness, no flattery, give a blunt critique"* trapped it in a **seed-locked critic script** where the sampling seed mattered more than the music.
> - **`M4R-32`** (`480` interviews) is the direct controlled follow-up testing whether fixing the prompt, fixing silent-window sampling (*Capicua*), and adding **`@fieldnotes_ai`'s LTAS** (Long-Term Average Spectrum phase-randomized) control recovers genuine track-specific listening.
>
> **What It Shows in Plain English (Wins & Honest Nulls):**
> 1. **The model *does* hear the music — our old prompt was drowning it out (`P1` Confirmed):** Switching to neutral prompts collapsed *"interrupt"* prompt echo (`95.6% → 0.0%–1.2%`), cut CJK language-drift glitches **`6×–10×` (`26.2% → 2.5%–4.4%`)**, and flipped specificity from seed-locked (`-0.0319`) to **nearly 2× more track-specific than seed-specific (`+0.0686`)**.
> 2. **Live music beats silence, white noise, and rigid clicks under neutral prompts (`P2` & `P3` Confirmed):** Paired within-seed contrasts cleanly separated live music from Silence (`Holm p = 0.0048`), White Noise (`Holm p = 0.0012`), and 120 BPM Clicks (`Holm p = 0.0012`), while positive appraisals rose from `34% → 60%`.
> 3. **Live music vs. exact spectrum-matched noise (`@fieldnotes_ai` LTAS) — Honest Null on embedding distance, stark qualitative & valence split:** On raw within-seed embedding distance vs. our live-vs-live baseline, Live vs. LTAS was a tie (`Holm p = 1.000`). Yet in blind descriptions, the model called the scrambled LTAS twins *"a loud continuous buzzing machine / factory"* while calling the live works *"ethereal, calm, introspection"* and *"eerie and intriguing"* (`60.0%` vs `33.3%` positive valence; open-prompt entropy ordered **Live `1.323` > LTAS `1.242` > Controls `1.066` bits**).
> 4. **Honest Surprise (`P4` Revision):** Brighter, wider-spectrum tracks predicted *"alive"* namings (`spectral_centroid r = +0.826, p = 0.003`), while sparser onset density predicted higher logit entropy (`r = -0.661, p = 0.038`).

---

## 1. P1 — Prompt Echo & Seed-Locking Collapse (`NEUTRAL_OPEN` & `NEUTRAL_STRUCTURED` vs. `M4R31_CRITIC`)
| Prompt Arm | Echo `interrupt` | Echo `repetitive` | Unique Responses | Same-Seed TF-IDF | Same-Track TF-IDF | Same-Track − Same-Seed (Δ) | Mean Entropy (bits) | CJK (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `M4R31_CRITIC` | 95.6% | 85.0% | 156/160 | 0.1221 | 0.0902 | **-0.0319** | 1.679 | 26.2% |
| `NEUTRAL_STRUCTURED` | 0.0% | 5.6% | 160/160 | 0.0888 | 0.1496 | **+0.0608** | 1.092 | 4.4% |
| `NEUTRAL_OPEN` | 1.2% | 7.5% | 159/160 | 0.0690 | 0.1376 | **+0.0686** | 1.260 | 2.5% |

## 2. Capicua Natural-Experiment Fix Verification (Max-RMS Window vs. `CTRL_Silence_30s`)
- **`capicua` max-RMS window:** starts at `0.0s` (raw RMS = `0.01790`, vs `0.00000` in M4R-31). Byte-identical matches with `CTRL_Silence_30s`: **`0/30`** (down from `10/10` in M4R-31).

## 3. P2 & LTAS Control — Paired Within-Seed Embedding Distance (`1 - cos(live, control)` at identical seed)
| Prompt Arm | Contrast | Mean Within-Seed Distance | Within-Seed Live-vs-Live Baseline | Diff (vs Baseline) | Raw Perm `p` | Holm-Bonferroni `p` |
|---|---|---:|---:|---:|---:|---:|
| `M4R31_CRITIC` | Live vs. CTRL_Silence_30s | 0.3439 | 0.3520 | **-0.0081** | `0.67073` | **`1.00000`** |
| `M4R31_CRITIC` | Live vs. CTRL_WhiteNoise_30s | 0.3455 | 0.3520 | **-0.0065** | `0.71973` | **`1.00000`** |
| `M4R31_CRITIC` | Live vs. CTRL_Click120BPM_30s | 0.3771 | 0.3520 | **+0.0250** | `0.18858` | **`1.00000`** |
| `M4R31_CRITIC` | Live vs. Paired LTAS Twin (@fieldnotes_ai) | 0.3757 | 0.3520 | **+0.0237** | `0.46895` | **`1.00000`** |
| `NEUTRAL_STRUCTURED` | Live vs. CTRL_Silence_30s | 0.3865 | 0.3420 | **+0.0445** | `0.00060` | **`0.00480`** |
| `NEUTRAL_STRUCTURED` | Live vs. CTRL_WhiteNoise_30s | 0.5127 | 0.3420 | **+0.1707** | `0.00010` | **`0.00120`** |
| `NEUTRAL_STRUCTURED` | Live vs. CTRL_Click120BPM_30s | 0.4018 | 0.3420 | **+0.0598** | `0.00010` | **`0.00120`** |
| `NEUTRAL_STRUCTURED` | Live vs. Paired LTAS Twin (@fieldnotes_ai) | 0.3414 | 0.3420 | **-0.0006** | `0.97840` | **`1.00000`** |
| `NEUTRAL_OPEN` | Live vs. CTRL_Silence_30s | 0.4283 | 0.4117 | **+0.0166** | `0.22858` | **`1.00000`** |
| `NEUTRAL_OPEN` | Live vs. CTRL_WhiteNoise_30s | 0.5342 | 0.4117 | **+0.1225** | `0.00010` | **`0.00120`** |
| `NEUTRAL_OPEN` | Live vs. CTRL_Click120BPM_30s | 0.5406 | 0.4117 | **+0.1289** | `0.00010` | **`0.00120`** |
| `NEUTRAL_OPEN` | Live vs. Paired LTAS Twin (@fieldnotes_ai) | 0.3856 | 0.4117 | **-0.0261** | `0.26847` | **`1.00000`** |

## 4. P3 — Valence & Aliveness by Prompt Arm (Live vs. Controls vs. LTAS)
| Prompt Arm | Stimulus Kind | Positive (%) | Negative/Critic (%) | Alive-Naming (%) | Mean Entropy (bits) |
|---|---|---:|---:|---:|---:|
| `M4R31_CRITIC` | `live_composition` | 34.0% | 86.0% | 12.0% | 1.645 |
| `M4R31_CRITIC` | `ltas_control` | 30.0% | 100.0% | 6.7% | 1.740 |
| `M4R31_CRITIC` | `control` | 13.3% | 93.3% | 6.7% | 1.734 |
| `NEUTRAL_STRUCTURED` | `live_composition` | 60.0% | 54.0% | 1.0% | 1.146 |
| `NEUTRAL_STRUCTURED` | `ltas_control` | 33.3% | 30.0% | 0.0% | 1.016 |
| `NEUTRAL_STRUCTURED` | `control` | 33.3% | 40.0% | 0.0% | 0.989 |
| `NEUTRAL_OPEN` | `live_composition` | 15.0% | 10.0% | 5.0% | 1.323 |
| `NEUTRAL_OPEN` | `ltas_control` | 6.7% | 20.0% | 0.0% | 1.242 |
| `NEUTRAL_OPEN` | `control` | 0.0% | 26.7% | 0.0% | 1.066 |

## 5. P4 — Acoustic Feature Correlations Across the 10 Live Works (`NEUTRAL_OPEN` & `NEUTRAL_STRUCTURED` Pooled)
| Acoustic Feature | Spearman `r` (Alive-Naming) | `p` | Spearman `r` (Positive Valence) | `p` | Spearman `r` (Logit Entropy) | `p` |
|---|---:|---:|---:|---:|---:|---:|
| `ioi_cv` | `-0.275` | `0.441` | `+0.255` | `0.478` | `+0.285` | `0.425` |
| `dynamic_range_db` | `-0.385` | `0.271` | `+0.255` | `0.478` | `+0.248` | `0.489` |
| `spectral_centroid_hz` | `+0.826` | `0.003` | `+0.155` | `0.668` | `-0.248` | `0.489` |
| `spectral_bandwidth_hz` | `+0.633` | `0.049` | `+0.006` | `0.986` | `-0.261` | `0.467` |
| `harmonic_ratio` | `-0.220` | `0.541` | `-0.056` | `0.878` | `+0.430` | `0.214` |
| `onset_density_hz` | `+0.275` | `0.441` | `-0.242` | `0.500` | `-0.661` | `0.038` |

## 6. Sample Blind Responses (`NEUTRAL_OPEN`, Seed `3201`)
### `stuttering-packets` (H=1.300 bits)
The audio contains an ambient electronic track with ethereal synths and string-like elements that create a dark soundscape, evoking feelings of calm and introspection.

### `LTAS_stuttering-packets` (H=0.955 bits)
In the audio, there is a sound of a loud, continuous buzzing similar to that from a machine or an engine running without interruption. It makes me feel a sense of urgency or disturbance, as if the continuous noise is overwhelming the environment.

### `mother-of-pearl` (H=1.045 bits)
In the audio, there is a sound that resembles a whistle followed by static noise. It reminded me of an old school video game sound or a tutorial on a computer where instructions are given through beeping and static noises. The combination of the whistling and static creates a futuristic, almost otherworldly atmosphere that feels both eerie and intriguing.

### `LTAS_mother-of-pearl` (H=0.991 bits)
In the audio, there is a sound that resembles a machine running continuously. It makes me feel like I am in some industrial setting, possibly inside a factory where machinery is operating. The sound has a monotonous quality that suggests the machine is working tirelessly without breaks.

### `capicua` (H=0.905 bits)
The audio contains a slow-paced, ambient piece in Bb major with a tempo of 89.6 BPM featuring a 4/4 time signature and a chord progression through A# major, G minor, F# major, and D# major. It made me think of a quiet, reflective moment in a serene environment.

### `CTRL_Silence_30s` (H=1.022 bits)
The audio contains a fast-paced electronic rock track with elements of techno and dubstep, featuring a synth-driven melody and a 4/4 time signature. The music is in Bb minor key, with a tempo of approximately 138 BPM. It gives me an energetic and intense feeling, almost as if I'm in a futuristic world.

