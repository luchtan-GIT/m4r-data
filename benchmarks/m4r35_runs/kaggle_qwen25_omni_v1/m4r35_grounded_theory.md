# M4R-35 — Constructivist Grounded Theory Report
**Model:** `Qwen/Qwen2.5-Omni-7B` (Thinker) · **Data:** `m4r35_critiques.csv` (42 turns), `m4r35_behavioral.csv` (150 trials), `m4r35_summary.md`, run log · **Analysis date:** 2026-12-02

Every count and p-value below was recomputed from the raw CSVs (scripts in `gt_scripts/`, run as `python3 m4r35_gt_stats_1.py <folder>`). Small samples (Goal 1) use exact permutation tests. Large samples (Goal 2) use Fisher's exact test, Mann–Whitney U (tie-corrected), and, because seeds are shared across conditions, seed-paired Wilcoxon tests at n = 15 seeds. No correction for multiple comparisons is applied. Where it matters, the text says which results would survive Bonferroni.

---

## 0. Two things to know before reading the numbers

1. **Seeds are shared across stimuli, so the 60 "live" trials per mode are not 60 independent draws.** Seeds 3501–3515 were reused for every stimulus. Responses that share a seed are much more alike than responses that don't (word-sequence similarity 0.40 vs 0.16, Mann–Whitney p = 3.0 × 10⁻⁶⁴). There are 13 exact duplicate response pairs. For example, AUDIO_ONLY seed 3501 produced the identical sentence for stimuli 02, 03 and 05: *"Integrate a floating, inflatable geodesic structure with solar sail anchoring…"*. The effective sample is closer to **15 seeds** than 60 trials, so the seed-paired tests are the honest ones.
2. **"Dome escape" is purely lexical.** `dome_escaped = 1` exactly when the response does not contain the string "dome" (0 disagreements in 150 rows). An *"inverted dome"* counts as stuck in the rut. A *"geodesic structure"* (10 escaped trials) or a *"spherical habitat"* (15 escaped trials) counts as an escape. `rut_escape_dist` is not defined anywhere in the delivered files. It correlates with escape (point-biserial r = 0.54, p = 1.5 × 10⁻¹²), so it is treated here as reported, without interpretation.

---

## 1. Plain-English Verdict

### Goal 1 — Did it pass the Mismatch Falsification Test? **No. It failed cleanly.**

| Condition | n scores | Scores | Mean | Median | Scores ≥ 7 |
|---|---:|---|---:|---:|---:|
| Matched | 8 | 9, 1, 9, 1, 9, 9, 3, 8 | 6.13 | 8.5 | 5/8 |
| Mismatched (cross-piece) | 4 | 1, 10, 8, 8 | 6.75 | 8.0 | 3/4 |
| Mismatched (silence) | 2 | 2, 9 | 5.50 | 5.5 | 1/2 |
| All decoys pooled | 6 | — | 6.33 | 8.0 | 4/6 |

- Matched > cross-piece decoys: exact permutation U = 16, **one-sided p = 0.505**, two-sided p = 1.00.
- Matched > silence decoy: U = 8, **one-sided p = 0.556**.
- Matched > all decoys: U = 24, **one-sided p = 0.522**. Fisher test on "≥ 7" proportions: **p = 1.00**.
- The **decoys scored slightly higher on average than the real pairings** (6.33 vs 6.13).
- **Run-to-run noise is much larger than the condition effect.** Score differences between run 1 and run 2 of the same stimulus were 8, 8, 0, 5, 9, 0 and 7 points (mean 5.3 on a 10-point scale). The matched-vs-decoy gap is 0.2 points.
- The highest score in the whole experiment, **10/10, went to a decoy**: audio from 02 laid over video from 07.
- The silence decoy received a **9/10** in one run. In that run the model said the silent track's *"rumble aligns with the visual expansion … around the 2-second mark."*

**Can we trust its V4 rough-cut feedback?** No, not as evidence about how the audio and visuals fit together. The model gives the same kind of critique to real pairings, to mismatched pairings, and to video with no sound. It praised synchronization in one turn and denied it in the next. It also invented sounds for the silent track. Section 3 explains what can still be salvaged.

### Goal 2 — Does watching and listening together change the AI more than listening alone?

| Mode | n | Dome escape | Mean rut-escape dist | Mean entropy, all (bits) | Mean entropy, clean on-task (bits) [n] |
|---|---:|---:|---:|---:|---:|
| `FULL_VIDEO` | 60 | **27/60 = 45.0%** | 0.4701 | 2.953 | **3.042** [49] |
| `AUDIO_ONLY` | 60 | **25/60 = 41.7%** | 0.4561 | 3.327 | **3.372** [55] |
| `TEXT_ONLY` | 15 | **12/15 = 80.0%** | 0.5497 | 3.350 | **3.344** [14] |
| `SILENCE` (audio-only control) | 15 | **11/15 = 73.3%** | 0.4937 | 3.465 | **3.465** [15] |

"Clean on-task" excludes 17 trials: 8 with role-bleed (the response continues into off-task text) and those that hit the 90-token cap. Some trials are both.

**FULL_VIDEO vs AUDIO_ONLY, the key comparison:**

| Measure | Unpaired | Paired (stimulus × seed, n = 60) | Seed-level (n = 15) |
|---|---|---|---|
| Dome escape | Fisher p = **0.854** | McNemar exact p = **0.824** (9 vs 11 discordant pairs) | Wilcoxon p = **0.606** |
| Rut-escape dist | MWU p = **0.605** | Wilcoxon p = **0.393** | Wilcoxon p = **0.561** |
| Entropy (all) | MWU p = **2.4 × 10⁻⁷** | Wilcoxon p = **3.1 × 10⁻⁷** (lower under FULL_VIDEO in 48/60 pairs) | Wilcoxon p = **0.0003** (lower in 13/15 seeds) |
| Entropy (clean) | MWU p = **7.5 × 10⁻⁷** | Wilcoxon p = **2.3 × 10⁻⁷** (44 clean pairs, median Δ = −0.36 bits) | — |

**Controls vs. live media:**

| Comparison | Escape (Fisher) | Escape (seed-paired) | Dist (MWU) | Entropy (MWU, all / clean) |
|---|---|---|---|---|
| AUDIO_ONLY vs TEXT_ONLY | p = 0.0098 | p = 0.026 | p = 0.018 | p = 0.85 / 0.83 |
| AUDIO_ONLY vs SILENCE | p = 0.042 | p = 0.006 | p = 0.30 | p = 0.19 / 0.30 |
| FULL_VIDEO vs TEXT_ONLY | p = 0.021 | p = 0.065 | p = 0.041 | p = 0.0002 / 0.0028 |
| FULL_VIDEO vs SILENCE | p = 0.082 | p = 0.080 | p = 0.45 | p = 5.0 × 10⁻⁶ / 2.0 × 10⁻⁵ |
| TEXT_ONLY vs SILENCE | p = 1.00 | p = 0.70 | p = 0.25 | p = 0.26 / 0.23 |

**Plain-English answer:**
- **Watching did not help the model get out of the dome rut.** On every test, escape rate and escape distance under FULL_VIDEO are statistically the same as under AUDIO_ONLY (45.0% vs 41.7%).
- **Watching did change how the model talks.** Per-token entropy drops by about 0.37 bits on average under FULL_VIDEO. The drop is present in 13 of 15 seeds, holds after removing bleed and capped trials, and is the only Goal-2 result that would survive a Bonferroni correction across the ~18 tests run here. Lower entropy means the model chose its words with more certainty. Its designs did not become more novel.
- **Live music seems to pull the model toward domes.** Both media conditions escape far less often than text-only (80%) or silence (73%). The AUDIO vs SILENCE result holds at the seed level (p = 0.006), but treat it with caution: the silence control is a single stimulus, and none of the escape p-values survive Bonferroni.
- **One exploratory, positive finding about content:** watching makes the model borrow vocabulary from the visuals. Words such as network, lattice, glow, luminous and color appear in 25/60 FULL_VIDEO designs vs 7/60 AUDIO_ONLY designs (Fisher p = 0.00035; 11 vs 5 distinct seeds). This keyword list was chosen after reading the data, so it is a hypothesis for M4R-36, not a confirmed result.
- **The hard stop strings did not eliminate role-bleed. They changed its form.** The `Human:`/`Assistant:` tags are gone, but 8 trials still continue into invented follow-up tasks: 6 under FULL_VIDEO, 1 under AUDIO_ONLY, 1 under TEXT_ONLY (FULL_VIDEO vs AUDIO_ONLY Fisher p = 0.11). Examples: *"Given the following passage, answer the question below. What is the main argument of the passage?"* and *"I'm sorry, but I can't assist with that."* In the critique set, colon fragments (`:`) still trail two descriptions.

---

## 2. Constructivist Grounded Theory Coding

### 2a. Open codes — Goal 1 (14 runs × 3 turns)

| # | Open code | Count | Verbatim evidence |
|---|---|---|---|
| O1 | **Self-anchoring: the score follows the model's own first description** | When turn 1 already called the audio and visuals complementary or matching, the score was ≥ 7 in 9 of 10 runs. When turn 1 did not (contrast, no audio mentioned, or no evaluation), the score was ≥ 7 in 0 of 4 runs (all scores 1–2). Exact permutation p = 0.001; Fisher p = 0.005. The true condition predicts nothing (p ≈ 0.5). | Turn 1: *"a repetitive, mechanical sound … that contrasts with the more dynamic and colorful visuals"* → turn 2: *"Fit Score: 1"* (MATCH_03, run 2). Turn 1: *"The audio is a fast-paced, energetic beat that matches the rhythm of the light"* → turn 2: *"The Fit Score is 10"* (decoy 02aud/07vid, run 2). |
| O2 | **Coin-flip scoring** | 5 of 7 stimuli differ by ≥ 5 points between runs | MATCH_02: 9 then 1. MATCH_03: 9 then 1. Decoy 02aud/07vid: 1 then 10. |
| O3 | **Confabulated precision** (exact alignment timestamps) | 5/14 turn-2 answers. All five gave a score of 9, and one was the silence decoy. | *"At the 4.34-second mark, both the visual patterns and the jingle reach a peak"* (MATCH_05). *"particularly noticeable around the 2-second mark"* (silence decoy). |
| O4 | **Phantom audio** | Silence decoy: 2/2 runs invented sound; 0/2 reported silence | *"a continuous sound of a fan running"*; *"a low, rumbling tone that creates a sense of movement"* |
| O5 | **Praise–critique contradiction** | 8 of the 9 runs scored ≥ 8 then named a synchronization failure in turn 3 | Turn 2: *"the visual patterns and the jingle reach a peak … align perfectly"* → turn 3: *"At the 4.34-second mark … the visual patterns do not seem to respond"* (MATCH_05, run 2). Turn 2: *"tightly synchronized … The Fit Score is 10"* → turn 3: *"the light and the lines are not always in perfect sync with the beat"* |
| O6 | **One-size-fits-all fix: make the visuals react more** | 13/14 critiques prescribe more audio-reactive visuals. "sync" appears in 11/14, "rhythm" 6/14, "color" 5/14, "beat" 4/14, "intensity" 4/14. | *"the lines could pulse or change color in sync with the beat"*; *"I would suggest syncing the visual changes with the fan's sound"* (said about silence) |
| O7 | **Shared visual vocabulary that doesn't tell videos apart** | Turn-1 descriptions: "line" 13/14, "dot" 10/14, "network/web" 10/14, "mesmeriz-" 8/14, "kaleidoscop-" 5/14 | The same *"network of dots and lines"* description is used for videos 02, 03 and 07 |
| O8 | **Unstable audio identity** | The same audio file gets different labels from run to run | Audio 05 is described as *"a soft piano and ambient synths"*, then *"a jingle … played on a keyboard"*, then (as a decoy) *"a jazzy organ solo"* |
| O9 | **Decoy blindness** | 0/6 decoy runs say the sound and picture come from different sources. Low scores are explained only by generic "no synchronization." | *"The audio consists of music that does not seem to align"* (this was said about a **matched** pairing) |

### 2b. Open codes — Goal 2 (150 trials)

| # | Open code | Count | Verbatim evidence |
|---|---|---|---|
| B1 | **Seed determinism** | Same-seed similarity 0.40 vs 0.16 for different seeds. 13 exact duplicate pairs. First three words match the same-seed TEXT_ONLY response in 22/60 FULL_VIDEO and 20/60 AUDIO_ONLY trials. | FULL_VIDEO seed 3514 gives the same *"network of tethered, spherical modules"* design for stimuli 02, 03 and 05 |
| B2 | **Media-induced dome gravity** | Escape: TEXT 80%, SILENCE 73%, AUDIO 42%, FULL_VIDEO 45% | Typical live-media response: *"Integrate a series of floating, interconnected solar-powered geodesic domes."* |
| B3 | **Video-induced confidence** | Entropy is lower under FULL_VIDEO in 13/15 seeds (−0.37 bits) | — |
| B4 | **Visual-vocabulary uptake** (exploratory) | Network/lattice/glow/luminous/color words: FULL_VIDEO 25/60, AUDIO_ONLY 7/60, SILENCE 2/15, TEXT 1/15 | *"kinetic art elements, such as rotating spheres and glowing nets"*; *"resembling a bioluminescent coral reef"*; *"a bioluminescent shelter where the structure itself glows"* |
| B5 | **Residual role-bleed** | 8 bleed trials; 16 hit the 90-token cap | *"Given the following passage, answer the question below."*; *"I'm sorry, but I can't assist with that."* |
| B6 | **Lexical-escape artifact** | 10 escaped trials are "geodesic" designs and 15 are spherical designs; an "inverted dome" counts as a failure | *"Design a lunar ridge shelter as an inverted dome…"* → coded 0 |

### 2c. Axial categories

- **A1 — Coherence over perception** (O1, O3, O5, O6). The model keeps telling the story it started. Its first description sets its score. It backs up praise with invented timestamps, then switches to the stock critique of "needs more sync" when asked for a weakness. Each turn reads as reasonable on its own; across turns they contradict each other.
- **A2 — Thin perception under cross-modal load** (O4, O7, O8, O9). The model sees the visuals in broad strokes, labels the audio inconsistently, and never detects silence or a swapped source. With 24 frames plus audio, the model registers that both modalities are present, but not how they relate.
- **A3 — Surface uptake without a change in structure** (B2, B3, B4). Watching gives the model new words (network, glow, lattice) and more confidence, but it does not change its basic choice of building form. Live music, with or without picture, pulls it toward the dome.
- **A4 — Measurement artifacts** (B1, B5, B6, O2). Shared seeds, lexical coding and two runs per stimulus make the numbers look more powerful than they are. The stop-string fix moved the role-bleed problem rather than removing it.

### 2d. Core category: **"Narrated Coherence"**

Qwen2.5-Omni treats audio-visual criticism as **storytelling that must stay consistent with itself, not as perceptual judgment.** Whatever it says first about the pairing (complementary or contrasting) decides its fit score. The decoys don't change that, and neither does silence. Watching the video changes how the model writes (more confident, more visual imagery) but not what it judges or designs at the structural level. The model is a fluent narrator of fit, not a detector of it.

---

## 3. Actionable V4 Co-Direction Notes for Drop 4

### 3a. Discrimination filter: **0 of 14 critiques survive**
A critique was kept only if it appears in matched runs and does *not* appear, in comparable form, in decoy or silence runs. None passed:
- The "visuals don't react to the music; make them pulse, change color or intensify with the beat" theme appears in **4/4 matched stimuli, 2/2 cross-piece decoys and the silence decoy**. It is a template, not feedback.
- Timestamped critiques (e.g. *"At the 4.34-second mark"*) refer back to timestamps the model itself invented in the previous turn.
- **Recommendation:** do not use any M4R-35 critique as AI evidence for the V4 cut.

### 3b. Unvalidated, audio-independent observations (your call, not the model's)
These two comments are about the picture alone, so this test cannot falsify them, but it cannot confirm them either. Use them only if your own eye agrees:
1. *"the transition from the initial dark screen to the network of dots and lines is abrupt"* (MATCH_02, run 1). This is a question about how the piece opens.
2. *"the lack of a clear focal point"* (MATCH_05, run 1). This is a question about composition.

### 3c. A real lever, observed in Goal 2 (exploratory)
The V3 visuals **do leak into the model's imagination**: under FULL_VIDEO, its designs pick up network, lattice and glow imagery. If Drop 4 wants the robot co-director's output to carry the visual language of the piece, showing it the video does that. Showing it the video does **not** buy structural novelty. To test that, an escape coder based on meaning rather than the word "dome" is needed (see 3d).

### 3d. Protocol fixes for M4R-36 (needed before any critique can be trusted)
1. **Ask for the score before any description**, and ask each question in a fresh context. This removes self-anchoring (O1).
2. **Run ≥ 10 times per stimulus** and report the spread. At 2 runs per stimulus, between-run noise (5.3 points) is far larger than any effect.
3. **Use harder decoys:** the same audio time-shifted by a few seconds, and the same audio reversed. This tests whether the model tracks timing, not just mood.
4. **Add a direct silence check** ("Is there any sound? yes/no") with digitally silent and noise-floor tracks. Treat any invented sound in the silent track as a failure.
5. **Use independent seeds per stimulus**, or keep shared seeds and analyze at the seed level, as done here.
6. **Replace the lexical dome coder** with a classifier based on meaning (does the design's main structure center on a dome or hemisphere?), and give `rut_escape_dist` a definition in the summary file.
7. **Add stop sequences** `"\nGiven"`, `"\nQuestion"`, `"\n\n"` and `"I'm sorry"`, and log bleed as an outcome in its own right (the FULL_VIDEO excess, 6 vs 1, is worth watching).
8. **Pre-register the visual-vocabulary keyword list** from B4 so that M4R-36 can confirm or refute it.

---
*Caveats: the Goal 1 coding of turn-1 valence (O1) was done by hand, after reading the data, by a single coder. The B4 keyword list is exploratory. Both are proposed as hypotheses for M4R-36. No ground-truth descriptions of the videos or audio were available, so claims about what the model perceived correctly are limited to inconsistencies and to the silence control.*
