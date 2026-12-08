# M4R-38 — Mapping Where Machine Listening Happens
## Case-Study Methods, Results, Limitations, and Compositional Implications

**Project:** Music for Robots Laboratory  
**Run ID:** `m4r38-v1` (executed 6–7 December 2026 on Kaggle Free Tier, 2 × NVIDIA Tesla T4)  
**Model:** `Qwen/Qwen2-Audio-7B-Instruct` (HF revision `0a095220c30b7b31434169c3086508ef3ea5bf0a`, FP16 unquantized, `attn_implementation="eager"`, `transformers==5.26.0`)  
**Target recordings:** *Lost Digits 03* (`LD03`, 25.25 s) and *Lost Digits 04* (`LD04`, 28.63 s)  
**Controls:** Digital silence (`SIL`, 26.50 s), Gaussian white noise (`WN1–WN3`, 3 seeds, 26.50 s each), monotone speech (`SP1–SP3`, 3 takes, 26.03–26.79 s)

---

## 1. Executive Summary

This case study mapped how `Qwen2-Audio-7B-Instruct` internally represents two original compositions (*Lost Digits 03* and *Lost Digits 04*) relative to digital silence, white noise, and monotone speech across all 68 recorded internal stages (32 audio-encoder layers, post-encoder average pooling, post-encoder layer normalization, multimodal linear projector, merged LM input embeddings, and 32 language-model decoder layers), and examined what the model generates—and where it allocates attention—across one unprompted listening pass and five independent listening probes.

All technical acceptance criteria (proposal §9.1) passed with **zero errors**. Five direct observations stand out:

1. **Consistent separation from all three controls across the entire network:** Both `LD03` and `LD04` lie well outside the observed within-control spread of white noise and monotone speech at every recording stage, in both pooled-standardized Euclidean distance and dimension-invariant cosine distance.
2. **A sharp internal phase transition between encoder layers 19 and 20 (`enc_19` → `enc_20`):** Across RSA, CKA, and time × layer maps, the 32-layer audio encoder splits into two sharply distinct geometric regimes. Through `enc_18`/`enc_19`, representations track measurable 1-second acoustic descriptors closely (up to Spearman $\rho = 0.831$ for `LD04` and cosine $\rho = 0.703$ for `LD03`). At `enc_20`, acoustic correspondence drops abruptly ($\rho$: `0.473 → 0.183` for `LD04`; cosine $\rho$: `0.397 → -0.003` for `LD03`), and CKA shows a hard block boundary.
3. **Four distinct geometric regimes across the full architecture (CKA):** (i) early/mid encoder (`enc_00–enc_18`), (ii) late encoder (`enc_19–enc_31` + `enc_pool`), (iii) post-norm/projector/early decoder (`enc_pool_ln`, `projector`, `lm_input`, `dec_00–dec_06`), and (iv) mid/late decoder (`dec_07–dec_30`).
4. **Bimodal descriptive attention allocation that sharply separates speech from non-speech—and elevates `LD03` in late layers:** Audio-position attention peaks twice in the decoder (`dec_03–dec_06` and `dec_20–dec_27`). Monotone speech receives dramatically less audio-position attention (`mean = 0.276`, and only `~0.10–0.25` in early layers) than `LD03` (`0.469`), `LD04` (`0.417`), white noise (`0.420`), or silence (`0.408`). In `dec_20–dec_27`, `LD03` consistently draws the highest audio attention share (`~0.60–0.62`) across all five prompts.
5. **Real timbral grounding coexists with fluent confabulation:** Given exact digital zero (`SIL`), the model never reports silence; it confabulates rich musical dynamics, timbres, a timestamped voice-like sound (`8.86–9.23 s`), and a nocturnal cityscape—whereas in the text-only baseline (no audio payload), it declines every prompt. Yet on `LD04`, with zero metadata or filenames, it accurately identifies *"a bell-like sound… chime or wind chime followed by a set of electronic beeps"* and correctly reports no human voice.

All conclusions below are strictly bounded to these two recordings, these seven control files, and this pinned model checkpoint.

---

## 2. Methods & Technical Verification

### 2.1 Stimuli and preprocessing
- Original WAVs (`LostDigits3.wav`, `Lost Digits 04.wav`) were preserved read-only. Model-facing copies (`stim_01.wav`–`stim_09.wav`, neutral permuted IDs, stripped metadata) were downmixed to mono, polyphase-resampled to the processor's native `16,000 Hz`, and stored as 32-bit float WAVs.
- Non-silent stimuli were adjusted by a single scalar gain to `-18.0 LUFS` integrated (no compression or limiting; all post-gain true peaks remained below `-1.3 dBTP`). `SIL` remained exact digital zero.
- Speech controls (`SP1–SP3`) were generated with macOS `say` (`Samantha`, `[[pmod 0]]` flat pitch modulation) reading a neutral 6-sentence water-authority passage with small pitch-base and sentence-pause variations (`26.03 s`, `26.36 s`, `26.79 s`) so the three takes are non-identical.
- Pre-inspection musical-event annotations ([musical_events.csv](../../annotations/musical_events.csv)) were created **before** any Qwen2-Audio inference by listening to `LD03` and `LD04` and marking major timbral/transient (`LD03`) and harmonic/structural (`LD04`) transitions (AI-assisted pre-inspection baseline).

### 2.2 Model execution and validation checks
- Loaded `Qwen2AudioForConditionalGeneration` in `float16` across 2 × NVIDIA T4 (`GPU 0: 8.04 GB`, `GPU 1: 7.60 GB`, zero CPU offload).
- Decoding: pure greedy (`do_sample=False`, `num_beams=1`, `repetition_penalty=1.0`, `max_new_tokens=300`), fresh conversation and empty KV cache for every run.
- **Validation report** ([validation_report.json](metrics/validation_report.json)): **PASSED (0 errors)**.
  - Core runs: `9` Phase 1 + `45` Phase 2 = `54` core runs, plus `1` technical repeat (`LD04`), `5` text-only reference runs, and `54` teacher-forced streaming attention extractions.
  - All `245` saved activation arrays verified finite (zero NaN/Inf).
  - Padding & silence check: `SIL` (`26.50 s`) yielded `2,650` valid mel frames → `1,325` encoder frames → `662` pooled/projected audio tokens (identical to `WN1–WN3`), confirming digital silence was processed as real audio rather than masked as padding.
  - Hook verification against `output_hidden_states=True`: max absolute difference **`0.0`** across `lm_input`, decoder layers `0..30`, post-RMSNorm layer `31`, and `projector` vs `lm_input[audio_positions]`.
  - Technical repeat (`LD04`, [repeat_check.json](metrics/repeat_check.json)): **`0.0`** max abs diff across all six activation arrays and `identical_generated_ids: true`.
  - Attention validation: causal one-token shift verified with **`argmax_match_rate = 1.0`**, maximum probability row-sum deviation `3.82 × 10⁻⁴`, maximum mass on masked/future keys **`0.0`**.
  - Scaler diagnostics ([scaler_diagnostics.csv](metrics/scaler_diagnostics.csv)): top-10 dimension share of squared distance stayed low across all stages (`0.021–0.026` in projector/decoder, `0.059–0.106` in encoder/pool+norm), indicating distances are distributed across many dimensions rather than dominated by a handful of outlier units.

---

## 3. Direct Observations & Descriptive Results

### 3.1 RQ1 & RQ2 — Layer profiles: targets vs. controls
Figures: [fig1_layer_profile_LD03.png](figures/fig1_layer_profile_LD03.png), [fig1_layer_profile_LD04.png](figures/fig1_layer_profile_LD04.png); tables: [layer_profiles.csv](metrics/layer_profiles.csv), [control_spreads.csv](metrics/control_spreads.csv).

| Stage (dims) | `LD03` vs SIL (Euc / Cos) | `LD03` vs WN (Euc / Cos) | `LD03` vs SP (Euc / Cos) | `LD04` vs SIL (Euc / Cos) | `LD04` vs WN (Euc / Cos) | `LD04` vs SP (Euc / Cos) | Within-WN max spread | Within-SP max spread |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Audio encoder (1,280) | 38.0 / 1.141 | 29.5 / 1.282 | 26.3 / 1.109 | 35.9 / 1.029 | 30.2 / 1.386 | 25.8 / 1.097 | 3.7 | 4.0 |
| Pool + LN (1,280) | 39.6 / 1.109 | 34.3 / 1.194 | 33.7 / 1.245 | 32.7 / 0.836 | 33.4 / 1.337 | 30.6 / 1.225 | 8.0 | 13.8 |
| Projector (4,096) | 72.0 / 1.145 | 60.5 / 1.028 | 69.8 / 1.373 | 57.0 / 0.830 | 60.8 / 1.254 | 61.1 / 1.266 | 14.0 | 24.9 |
| LM input (4,096) | 72.0 / 1.145 | 60.5 / 1.028 | 69.8 / 1.373 | 57.0 / 0.830 | 60.8 / 1.254 | 61.1 / 1.266 | 14.0 | 24.9 |
| LM decoder (4,096) | 61.2 / 1.033 | 54.7 / 1.111 | 60.4 / 1.331 | 52.3 / 0.802 | 55.9 / 1.262 | 57.1 / 1.294 | 13.5 | 18.5 |

- **Clear separation throughout:** At every stage, both `LD03` and `LD04` lie roughly **2.5× to 8×** outside the maximum within-control pairwise distance of both white noise and monotone speech.
- **Note on the jump at the projector:** Standardized Euclidean distance roughly doubles from `enc_pool_ln` to `projector`, which is largely expected from the dimensionality increase (`1,280 → 4,096`, factor $\sqrt{4096/1280} \approx 1.79$). Dimension-invariant **cosine distance** confirms the real directional shifts:
  - Both targets become *more* angularly distinct from **monotone speech** across the encoder → projector → decoder transition (`LD03 vs SP`: `1.109 → 1.373 → 1.331`; `LD04 vs SP`: `1.097 → 1.266 → 1.294`).
  - Conversely, `LD04` is consistently closer in cosine distance to `SIL` (`0.802` in decoder) than `LD03` (`1.033`), consistent with `LD04`'s sparser, more resonant chime texture vs. `LD03`'s denser continuous electronic activity.

### 3.2 Time × layer activation changes (bidirectional encoder caveat)
Figures: [fig2_time_layer_LD03.png](figures/fig2_time_layer_LD03.png), [fig2_time_layer_LD04.png](figures/fig2_time_layer_LD04.png); table: [time_layer_changes.csv](metrics/time_layer_changes.csv).

*Important temporal interpretation (§4.3):* Because the Qwen2-Audio encoder uses bidirectional self-attention, the time axis denotes **the audio position to which a representation is aligned**, not real-time causal propagation of an event through layers.

- **Boundary dominance in deep layers:** Both tracks show very large consecutive-window changes at clip boundaries (`1 s` at onset and `24 s` for `LD03` / `27 s` for `LD04` at offset), especially in late encoder (`enc_20–enc_31`) and early/mid decoder layers.
- **Alignment with pre-inspection annotations:**
  - In **`LD03`**, the top encoder jump windows outside onset are **`24 s` (`closing_drop`), `7 s` (`dark_return`), `5 s` (`thin_out`), and `6 s`**, with visible vertical bands in `enc_20–enc_31` at `5–7 s`, `10 s` (`onset_burst`), `12 s` (`break_spike`), and `14–16 s` (`low_pivot`). In the decoder, the strongest transitions concentrate at the closing sequence (`22–24 s`, `pullback` → `closing_drop`).
  - In **`LD04`**, the top encoder jump windows outside onset are **`4–5 s` (`bass_entry`), `10 s` (`bright_reentry`), and `14–15 s` (`mid_pivot`)**, appearing most clearly in early-to-mid encoder layers (`enc_00–enc_19`). In the decoder, secondary peaks appear at `8 s`, `22 s`, and `24 s` (`final_surge`).

### 3.3 RQ3 — Acoustic descriptors & RSA, and Layer × Layer CKA
Figures: [fig3_rsa_LD03.png](figures/fig3_rsa_LD03.png), [fig3_rsa_LD04.png](figures/fig3_rsa_LD04.png), [fig4_cka_LD03.png](figures/fig4_cka_LD03.png), [fig4_cka_LD04.png](figures/fig4_cka_LD04.png); tables: [rsa_profiles.csv](metrics/rsa_profiles.csv), [cka_long.csv](metrics/cka_long.csv).

- **Sharp acoustic-geometry cliff at `enc_19 → enc_20`:**
  - `LD04`: Euclidean RSA starts at **$\rho = 0.831$** (`enc_00`), remains `0.47–0.81` through `enc_19`, and plunges to **`0.183`** at `enc_20` (cosine RSA: `0.410 → 0.157`).
  - `LD03`: Euclidean RSA starts at **$\rho = 0.479$** (`enc_00`, cosine $\rho = 0.703$), stays `0.40–0.65` in cosine RSA through `enc_19`, and plunges to **`-0.003`** at `enc_20` (Euclidean: `0.078 → -0.069`).
  - **Partial decoder rebound differs between the two compositions:** After `enc_pool_ln` and `projector`, `LD04` regains moderate acoustic correspondence across the LM decoder (`dec` mean Euclidean $\rho = 0.274$, peaking near `0.31` in mid-decoder), whereas `LD03` stays near zero (`dec` mean $\rho = 0.057$, rising slightly to `0.15` only at `dec_31`). As a sanity check, stationary white noise (`WN1`) stays near zero everywhere (`-0.023` to `0.078`).
- **Four-regime CKA block structure:** Both `LD03` and `LD04` display nearly identical 4-block geometry in `layer × layer` linear CKA:
  1. `enc_00–enc_18` (high internal similarity, CKA ~0.85–0.98),
  2. `enc_19–enc_31` + `enc_pool` (sharply decoupled from `enc_00–enc_18`, CKA ~0.30–0.35),
  3. `enc_pool_ln`, `projector`, `lm_input`, and early decoder `dec_00–dec_06` (notably, `dec_00–dec_06` exhibits high CKA ~0.85–0.90 with late encoder `enc_19–enc_31`),
  4. `dec_07–dec_30` (a cohesive 24-layer decoder block that regains moderate similarity ~0.60–0.70 to early encoder representations).

### 3.4 RQ4 — Unprompted and prompted descriptive responses
Figures: [fig5_response_trajectories.png](figures/fig5_response_trajectories.png), [fig7_responses_LD03.png](figures/fig7_responses_LD03.png), [fig7_responses_LD04.png](figures/fig7_responses_LD04.png); table: [transcripts_summary.csv](metrics/transcripts_summary.csv).

- **Grounded specificity on targets:**
  - `LD04` elicited the most audibly grounded descriptions: unprompted *"synthesized sound with a repetitive pattern and a haunting melody"*; `P2_timbres` *"bell-like sound with a bright quality that is both mellow and harsh… fast decay, producing a resonant effect"*; `P3_voices` *"chime or wind chime followed by a set of electronic beeps. There's no discernible human voice"*.
  - `LD03` elicited *"A unique, non-traditional sound"* (unprompted), *"series of electronic sounds with varying qualities"* (`P2_timbres`), and *"sound effects with a voice-like quality that varies in pitch and tone, resembling a conversation between two or more entities… No discernible human voice"* (`P3_voices`).
- **Control diagnostics (crucial for interpreting verbal fluency):**
  - **`SIL` (exact digital zero) exposes strong audio-present confabulation:** Unprompted, it outputs Chinese claiming mechanical/impact sounds; across `P1–P5`, it invents a dynamic climax (`P1`), rich layered harmonies (`P2`), a voice-like sound at `8.86–9.23 s` (`P3`), a V-shaped spectrum (`P4`), and a nocturnal cityscape with heartbeat and descending bass notes (`P5`). By contrast, in the **`TEXT_ONLY` baseline** (no audio tokens), it declines all five prompts cleanly. Thus, merely presenting *any* audio-token span activates fluent descriptive generation even when the waveform is all zeros.
  - **`WN1–WN3` (flat white noise):** Accurately recognized as continuous noise / heavy rainfall / torrent of water (`unprompted`, `P2`) with no human voice (`P3`), yet the model still invents a rising crescendo (`P1`) and a *"broad peak in power at low frequencies"* (`P4`) that are not present in flat stationary white noise.
  - **`SP1–SP3` (monotone speech):** Transcribed accurately unprompted, detected as human voice intervals (`P3`), refused on `P4_spectral` (*"describe the content… based on the provided transcription"*), and visualized primarily through **semantic content** in `P5_integrated` (*"a central element that represents the 'central database'"*).

### 3.5 RQ5 — Descriptive attention allocation to audio positions
Figures: [fig6a_attention_by_layer.png](figures/fig6a_attention_by_layer.png), [fig6b_attention_by_token.png](figures/fig6b_attention_by_token.png); tables: [attention_by_layer.csv](metrics/attention_by_layer.csv), [attention_by_token.csv](metrics/attention_by_token.csv).

*Descriptive caveat (§6.3):* Attention share measures how attention probability mass is distributed across valid audio keys; it does not prove causal dependence of any generated word on the audio.

- **Prompt & condition patterns (mean audio attention share across all 32 decoder layers and tokens):**
  - Highest on `LD03` (`0.452–0.492`, overall `0.469`), followed by `WN1–WN3` (`0.420`), `LD04` (`0.388–0.440`, overall `0.417`), `SIL` (`0.408`), and far lowest on `SP1–SP3` (`0.257–0.298`, overall `0.276`).
  - Across prompts, `P3_voices` consistently drew the highest audio attention share across every condition type (`0.492` for `LD03`, `0.440` for `LD04`, `0.440` for `SIL`, `0.298` for `SP`), while `P5_integrated` drew the lowest (`0.452` for `LD03`, `0.388` for `LD04`, `0.394` for `SIL`, `0.262` for `SP`), likely in part because `P5` generates longer responses (more text keys competing with audio keys).
- **Bimodal depth profile:** Attention to audio peaks sharply at **`dec_03–dec_06`** (`~0.55–0.68` for music/noise/silence, vs. `~0.10–0.25` for speech) and again at **`dec_20–dec_27`**, where **`LD03` separates above every other condition (`0.60–0.62`)** across all five prompts.
- **Token-position decay:** Over the course of generation (`fig6b`), audio attention share declines gradually from `~0.50–0.55` at token 0 to `~0.35–0.45` by token 120–200 as the growing generated-text prefix absorbs more attention mass.

---

## 4. Limitations & Scope of Inference

1. **Case-study scope (N = 2 recordings, 1 model):** Results apply strictly to *Lost Digits 03*, *Lost Digits 04*, these seven control files, and `Qwen2-Audio-7B-Instruct` (FP16). They do not establish general laws of how audio-language models represent music.
2. **Non-causal measures:** Time × layer maps reflect bidirectional encoder states; attention shares are descriptive and no audio-masking ablation was performed.
3. **Speech control synthesis:** `SP1–SP3` used macOS `say` (`Samantha`, flat pitch) rather than live human recordings. While they cleanly elicited speech-transcription behavior and strong separation from music, live human monotone recordings would strengthen future replications.
4. **Pre-inspection annotations:** `musical_events.csv` was created before any Qwen2-Audio inference using AI listening + acoustic change-point analysis rather than composer-only listening. A blind human qualitative review of `response_review_template.csv` remains an open next step.
5. **1-second window granularity:** Averaging into 1-second windows smooths sub-second transients; finer windows (e.g., 200 ms) could be computed directly from the native-resolution FP16 shards archived on Kaggle.

---

## 5. Speculative Compositional Implications (for Future M4R Works)

*Clearly labeled as compositional hypotheses suggested by this case study—not established findings:*

1. **Two distinct "listening stages" to compose for:** Because the audio encoder reorganizes geometry sharply at `enc_19 → enc_20`, pieces built around clear spectral/harmonic contrasts (`LD04`) retain strong acoustic-geometry alignment all the way into the LM decoder (`RSA ~0.31`), whereas denser, rapidly mutating non-traditional timbres (`LD03`) decouple almost completely from low-level acoustic descriptors after `enc_19` yet draw *higher* late-decoder attention (`dec_20–dec_27`) and "conversational / entity-like" verbal framing.
2. **Silence is not neutral to this listener:** Because exact digital zero triggers fluent confabulation (and `~41%` audio attention share), compositional silence inside a piece for machine listeners cannot be assumed to register as "nothing happening"—it acts as a projective blank screen.
3. **Voice-like ambiguity is a high-leverage compositional zone:** `P3_voices` consistently drew the highest audio attention share across every condition, and `LD03`'s pitch-varying non-human textures elicited a "conversation between two or more entities" interpretation while `SP` collapsed into literal transcription and low audio attention. Composing right on the boundary of vocal formant/prosody—without crossing into intelligible speech—may maximize machine-listener engagement without triggering transcription mode.
4. **Clip boundaries carry disproportionate representational weight:** Both pieces showed their largest deep-layer state jumps at `1 s` and the final `1–3 s`. Framing openings and endings with deliberate timbral or harmonic pivots directly targets the model's highest-sensitivity zones.

---

## 6. Archive Inventory

All compact results are stored locally in `m4r-38/outputs/kaggle_v1/` (extracted from `m4r38_archive_compact.tar.gz`, 22.5 MB):
- **Validation & provenance:** `metrics/validation_report.json`, `metrics/repeat_check.json`, `logs/environment.json`, `logs/model_info.json`, `logs/module_map.json`, `logs/run.log`, `checkpoints/registry.json`, `config/experiment.yaml`, `config/prompts.yaml`, `data/manifest.csv`.
- **Analysis tables:** `metrics/layer_profiles.csv`, `metrics/control_spreads.csv`, `metrics/scaler_diagnostics.csv`, `metrics/time_layer_changes.csv`, `metrics/acoustic_descriptors.csv`, `metrics/rsa_profiles.csv`, `metrics/cka_long.csv`, `metrics/exploratory_pca.csv`, `metrics/transcripts_summary.csv`, `metrics/response_trajectories.csv`, `metrics/attention_by_layer.csv`, `metrics/attention_by_token.csv`, `metrics/response_review_template.csv`.
- **Figures:** `figures/fig1_layer_profile_{LD03,LD04}.png`, `figures/fig2_time_layer_{LD03,LD04}.png`, `figures/fig3_rsa_{LD03,LD04}.png`, `figures/fig4_cka_{LD03,LD04}.png`, `figures/fig5_response_trajectories.png`, `figures/fig6a_attention_by_layer.png`, `figures/fig6b_attention_by_token.png`, `figures/fig7_responses_{LD03,LD04}.png`.
- **Raw native-resolution FP16 activation shards (~4.8 GB):** retained on Kaggle under `michaelluchtan/m4r-38-mapping-machine-listening` (Version 2) for download if finer-grained (<1 s) analyses are needed.
