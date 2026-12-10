# M4R-41: Silent Composition & The One-Way Ear
### Composing Music Purely With Vectors — And Trying to Pull It Back Into Sound

*Music For Robots Laboratory (`m4rlab.org`) · Experiment M4R-41 · Model: `Qwen2-Audio-7B-Instruct` (`FP16` generation / `FP32` feature inversion) · Source Stems: Michael Luchtan, *Lost Digits 04* (`28.625 s`, `16 kHz` mono)*

---

## 1. The Question: Can You Compose Without Sound Waves?

In our previous trilogy (**M4R-38 → M4R-40**), we mapped where machine listening happens inside `Qwen2-Audio-7B`, isolated which individual stems drive its perception, and proved that injecting a time-aligned difference vector ($\Delta_{\text{chime}}$) into **exact digital silence** at `enc_20` or the multimodal `projector` makes the model hear *"bells and possibly a glockenspiel."*

That left two irresistible follow-up questions for a composer:

1. **Can you actually *compose* purely in vector space** — mixing multiple stem vectors into duets, subtracting timbres to build hybrid instruments, arranging temporal form on a timeline, or erasing a real instrument from a finished mix using a negative vector — without ever bouncing a new `.wav` file?
2. **Can a human hear a Silent Composition?** If you take a composed vector trajectory inside the AI's audio encoder and reverse-engineer it back into a `.wav` file, do the bells come back out into the air?

In **M4R-41**, we tested both questions across **78 deterministic silent-composition runs** and **15 differentiable feature-inversion `.wav` reconstructions** (verified via blind round-trip listening).

The short answer is a striking split: **timbre composition and vector muting genuinely work inside the model's latent space** — including erasing real bells from a full mix with `100%` effectiveness — **but once sound crosses the Layer 19 → Layer 20 semantic cliff, it passes through a one-way door.** You can compose music there, and the AI hears it, yet no physical sound wave maps cleanly back to it.

---

## 2. Part 1 — Composing on Silence (and Muting Without a Mixer)

Using the four causal stem vectors extracted from *Lost Digits 04* in M4R-39 ($\Delta_{\text{chime}}$, $\Delta_{\text{robot}}$, $\Delta_{\text{ambient}}$, $\Delta_{\text{epiano}}$), we constructed 11 vector-only compositions and controls — injecting them frame-by-frame (`[T, D]`) into **exact digital silence (`SIL`)** (or into the real full mix `LD04_FULL` for negation) at both `enc_20` and `projector`, across three deterministic (`do_sample=False`) prompts (`P1_form`, `P2_timbres`, `P3_voices`).

### Key Results (`78` Greedy Runs)

| Piece / Condition | Host Audio | Vector Recipe | `enc_20` Chime / Robot Hits | `projector` Chime / Robot Hits | What the Model Heard |
|---|---|---|---:|---:|---|
| **`LD04_FULL_BASE`** | Real `LD04` | None (baseline) | `10` / `9` | `10` / `9` | *"A chime-like sound enters, following a pattern of descending notes… a bell-like sound with a bright quality"* |
| **`VECTOR_MUTE_CHIME_10`** | Real `LD04` | `−1.0 · Δ_chime` | **`1`** / `3` | **`1`** / `3` | Bells nearly gone; hears strings, harp, timpani, C-major chords |
| **`VECTOR_MUTE_CHIME_15`** | Real `LD04` | `−1.5 · Δ_chime` | **`0`** / `4` | **`0`** / `3` | **Bells 100% erased** while real bells play at full volume in the `.wav`; hears *"synth key melody… synth drum… synth bass"* |
| **`SIL_BASE`** | Silence (`0.0`) | None (baseline) | `0` / `3` | `0` / `3` | Standard silence confabulation (bass drum / synth pad) |
| **`SOLO_CHIME_SIL`** | Silence (`0.0`) | `+1.0 · Δ_chime` | `1` / `0` | **`4`** / `1` | *"a soft, melodic bell-like sound… accompanied by chimes and a glockenspiel"* |
| **`DUET_CHIME_ROBOT`** | Silence (`0.0`) | `+1.0 · Δ_chime + 1.0 · Δ_robot` | `1` / `0` | **`3` / `4`** | *"A synth bell melody enters, adding a joyful and slightly quirky character… driving bass"* |
| **`HYBRID_CHIME_MINUS_AMBIENT`** | Silence (`0.0`) | `+1.2 · Δ_chime − 0.8 · Δ_ambient` | `2` / `0` | **`6`** / `2` | **Strongest chime signal (`0` ambient hits):** *"a bell-like sound and synth arpeggios, creating a dreamy and mystical atmosphere… rich and full, with a noticeable reverb effect"* |
| **`FORM_CHIME_TO_ROBOT`** | Silence (`0.0`) | `Chime (0–14s) → Robot (14–28s)` | `2` / `0` | `0` / `1` | Bell timbre present at `enc_20`, but did not cleanly narrate A→B swap |
| **`FORM_ROBOT_TO_CHIME`** | Silence (`0.0`) | `Robot (0–14s) → Chime (14–28s)` | `1` / `0` | `0` / `0` | Did not cleanly reverse the chronological narrative |
| **`CONTROL_SHUFFLED_CHIME`** | Silence (`0.0`) | Time-shuffled `Δ_chime` frames | **`4`** / `1` | `1` / `1` | *"a single sound with a bell-like quality, characterized by a bright tone with a fast decay"* |
| **`CONTROL_RANDOM`** | Silence (`0.0`) | Norm-matched random noise | **`0`** / `1` | `1` / `2` | Ambient synth / white noise (no bells at `enc_20`) |

### Three Clear Takeaways from Part 1

1. **Vector Muting works cleanly (`10 → 1 → 0`):** Subtracting `1.5 · Δ_chime` from `LD04_FULL` completely erased *"bell/chime"* from `Qwen2-Audio-7B`'s output at both `enc_20` and `projector`, even though the real chime track was still playing untouched in the waveform. Meanwhile, the electronic/synth components survived (`3–4` hits).
2. **Vector algebra sharpens timbres:** Subtracting the ambient pad while boosting chimes (`+1.2 · Δ_chime − 0.8 · Δ_ambient`) on pure silence produced **more** chime mentions (`6`) and **zero** ambient mentions—stronger than injecting `+1.0 · Δ_chime` alone (`4`). Adding `Δ_chime + Δ_robot` produced a genuine dual-concept response (`3` chime + `4` synth/electronic hits at `projector`).
3. **Timbre is local; macro-form is fragile:** Randomly permuting the time order of `Δ_chime` frames (`CONTROL_SHUFFLED_CHIME`) *still* triggered `4` bell mentions at `enc_20` (while norm-matched noise triggered `0`). Conversely, arranging `Chime → Robot` vs. `Robot → Chime` or crescendo vs. decrescendo ramps on pure silence did **not** reliably steer the model's chronological story. Per-frame timbral identity is strongly steerable; long-range structural choreography on silence is still overridden by the decoder's text priors.

---

## 3. Part 2 — Can Humans Hear a Silent Composition? (The Brain-Scan-to-Audio Test)

If `Qwen2-Audio-7B` genuinely hears *"bells, chimes, and synth arpeggios"* from a vector injected into silence, what does that vector actually sound like if we translate it back into a `.wav` file?

Because `Qwen2-Audio`'s audio encoder (`conv1 → conv2 → 32 transformer layers`) is differentiable, we ran a 3-step **brain-scan-to-audio** inversion:

1. **Take the brain scan:** Record the target activation trajectory inside the audio encoder — either from the real recording (`LD04_FULL`) or from a synthetic Silent Composition (`h(SIL) + Δ_composed`).
2. **Throw away the audio:** Discard the `.wav` file completely and initialize a blank `128`-bin Whisper log-Mel spectrogram with random noise.
3. **Rebuild the audio from the snapshot alone:** Run Adam optimization to tweak the spectrogram until passing it through the frozen encoder reproduces the exact same activation delta, then convert the spectrogram back into a `16 kHz` `.wav` via Griffin-Lim (`64` iterations).

### An Important Engineering Lesson (v1 vs. v2)

Our first attempt (**v1**) ran inversion in `FP16` using raw MSE + cosine similarity at `enc_20`. It appeared to have high cosine similarity (`0.93–0.95`), yet all the resulting `.wav` files collapsed into a `-66 dB` noise floor that sounded like faint, identical clicks.

Diagnosing why revealed two real properties of `Qwen2-Audio`:
- **Anisotropy:** All `enc_20` frames share a ~94% common background mean direction, so raw cosine similarity starts at `0.95` on pure static.
- **FP16 gradient underflow:** Backpropagating through 20 `FP16` transformer layers with smoothness regularization pushed the spectrogram straight down to the silence floor.

In **v2**, we fixed both: we cast `audio_tower` to pure **`float32`**, initialized at mid-range energy, and optimized directly on the **mean-subtracted delta** $(h(\hat{M}) - h(\text{SIL}))$ vs. $\Delta_{\text{target}}$ for `400` Adam steps — plus we added a **pre-cliff (`enc_08`) vs. post-cliff (`enc_20`)** comparison and studio-leveled (`-18 LUFS`) listening copies.

### v2 Results: Hearing the `enc_19 → enc_20` Cliff Directly

| Reconstructed Track | Encoder Layer | Optimization `delta_cos` (Start → End) | Blind WAV Round-Trip `delta_cos` | What Human Ears Hear (`-18 LUFS` copy) | What `Qwen2-Audio-7B` Hears Blindly (`0` Steering) |
|---|---|---:|---:|---|---|
| **Real *Lost Digits 04* (pre-cliff)** | **`enc_08`** | `0.358 → 0.996` | **`0.784`** | Recognizable ghostly fragments of *Lost Digits 04* | Ambient synths/piano transitioning to drums/synth bass (`0` chime hits) |
| **Real *Lost Digits 04* (post-cliff)** | **`enc_20`** | `0.300 → 0.833` | `0.508` | Eerie bubbling / spectral texture | *"consistent, loud sound of liquid bubbling and gurgling… running water"* (`0` chime hits) |
| **Silent Solo Chime (pre-cliff)** | **`enc_08`** | `-0.108 → 0.725` | `0.154` | Faint recognizable chime/song traces in static | *"a quiet, ambient tone featuring a synthesizer and a flute. A gurgling sound…"* |
| **Silent Solo Chime (post-cliff)** | **`enc_20`** | `-0.243 → 0.375` | **`-0.018`** | Same eerie bubbling texture (no bells) | *"water bubbling and gurgling continuously"* |
| **Silent Duet (`Chime + Robot`)** | **`enc_20`** | `-0.143 → 0.504` | `0.025` | Eerie bubbling / dripping texture | *"water dripping into a container… high-pitched sound"* |
| **Silent Hybrid (`+1.2 Chime − 0.8 Ambient`)** | **`enc_20`** | `-0.212 → 0.477` | `-0.008` | Eerie bubbling / dripping texture | *"pouring of liquid into a container… water dripping"* |
| **Vector-Muted `LD04` (`−1.5 Δ_chime`)** | **`enc_20`** | `0.484 → 0.810` | `0.514` | Eerie spectral / liquid texture | *"machine-like sound… continuous, soothing stream of liquid"* |

*(Control sanity check: direct Whisper log-Mel → Griffin-Lim reconstruction of real `LD04_FULL` without touching the neural network achieved `0.991` round-trip cosine and **`10` chime hits**—proving Griffin-Lim itself preserves the bells cleanly.)*

---

## 4. What This Means: Un-Recordable Music & The One-Way Ear

Putting M4R-38, M4R-39, M4R-40, and M4R-41 together yields a complete, falsifiable picture of machine listening inside `Qwen2-Audio-7B`:

1. **Before the cliff (`enc_08`), the ear is still acoustic.** Rebuilding a `.wav` from a Layer 8 brain scan converges to **`0.996`** on real *Lost Digits 04* (`0.784` after Griffin-Lim) and **`0.725`** on a Silent Solo Chime—and both human listeners and the math confirm that recognizable fragments of the real song survive.
2. **After the cliff (`enc_20`), the ear is a one-way door.** Even on the *real* track, `enc_20` inversion drops to `0.833` (`0.508` after Griffin-Lim) and collapses into **neural audio metamers**—weird waveforms (bubbling water, mechanical drips) that land in the same deep-layer neighborhood without sounding like bells to human ears or to `Qwen2-Audio-7B` end-to-end.
3. **Silent Compositions live *off* the sound-wave manifold.** When we inject `h(SIL) + Δ_chime` or `+1.2 Δ_chime − 0.8 Δ_ambient` directly into `enc_20` / `projector`, the model genuinely hears *"bells, chimes, glockenspiel, and synth arpeggios."* Yet trying to invert that exact point back into a physical spectrogram caps at `0.375` (`-0.018` after Griffin-Lim). **No physical `.wav` file maps cleanly to that vector.**

That makes a Silent Composition **Music For Robots** in the strictest possible sense: music that can be mixed, sculpted, and muted directly inside an AI's conceptual ear, experienced by the machine listener, and yet **cannot be recorded into air**.

---

## 5. Honest Scope & Limitations

- **Single model & track:** Tested on `Qwen2-Audio-7B-Instruct` using the 4 stems of *Lost Digits 04*. Generalization to other audio-language models (e.g., `Qwen2.5-Omni`, Gemini native audio) remains open.
- **Unconstrained spectrogram inversion:** Our feature inverter optimized raw log-Mel pixels with only light Total Variation regularization and Griffin-Lim phase reconstruction (no learned neural vocoder or diffusion audio prior). A strong generative audio prior could likely project `enc_20` vectors onto cleaner-sounding nearby waveforms—though doing so would test what the *prior* invents, whereas unconstrained inversion tests what `enc_20` itself actually retains.
- **Form vs. timbre:** While per-frame timbre implantation and vector muting succeeded cleanly, macro-level temporal sequencing (`A→B` vs. `B→A`) and dynamic envelopes on pure silence did not overcome the model's silence confabulation priors.

---

### Reproducibility & Artifacts
- **Part 1 Pipeline & Data:** [silent_composition.py](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/src/silent_composition.py) · [silent_composition_results.csv](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/outputs/kaggle_v3/m4r41_out/silent_composition_results.csv) · [fig_m4r41_silent_composition.png](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/outputs/kaggle_v3/m4r41_out/fig_m4r41_silent_composition.png)
- **Part 2 v2 Float32 Delta-Inversion:** [inversion_v2.py](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/src/inversion_v2.py) · [inversion_v2_results.csv](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/outputs/kaggle_v2_fp32/m4r41_v2_out/inversion_v2_results.csv) · [fig_m4r41_v2_inversion.png](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/outputs/kaggle_v2_fp32/m4r41_v2_out/fig_m4r41_v2_inversion.png)
- **Playable `-18 LUFS` Reconstructed WAVs (v2):** [reconstructed_wavs_v2/](file:///Users/luchtan/Studio/Teaching%20Studio/m4r-41-silent-composition/outputs/kaggle_v2_fp32/m4r41_v2_out/reconstructed_wavs_v2)
