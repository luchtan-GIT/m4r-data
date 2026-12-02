# M4R-37 — The Ear Inside: How a Model Listens to All Caught Up

Dec 2, 2026 · @Miki

> **Pre-Registration Freeze Note (`M4R-37`):** Numbered **`M4R-37`** in the Music For Robots Laboratory ledger (following `M4R-36: All Caught Up RAW vs. AUTO`). To achieve the full `~60`-window statistical power specified in Study 3, this pre-registered run pairs *All Caught Up 1* (`158.6s`, `14` windows + exact 16-section ground-truth boundaries for MEX-SB) with four companion unquantized works from the same studio cycle: *Stuttering Packets* (`199.9s`, `18` windows), *Shivering Timbers v2* (`65.6s`, `5` windows), *Shivering Timbers v3* (`65.6s`, `5` windows), and *Rusty Electrics* (`184.0s`, `17` windows) — **`~59` windows × `6` versions = `~354` clips + `CTRL_Silence_20s`**.


## At a glance

A predictive "ear" model turns the audio of *All Caught Up* into a surprise curve. Three studies then test Qwen against that curve: its internal states, its behavior, and its own account.

&#91;embedded content: M4R-36 pipeline · one ear, three tests\]

Every clip that Studies 2–4 play to Qwen comes from the same six versions. The only input you supply is the audio, and everything runs on Kaggle's free tier.

## The question and the idea

M4R-36 measures listening where it happens, in the model's predictions and internal states, and uses the model's words only last, as one more piece of evidence. Earlier M4R runs read the text a model wrote after the music. That text turned out to be mostly narration: prompt echo in M4R-31, and in M4R-35 a model that could not tell its matched audio from swapped audio. The one robust M4R-35 effect, a drop in entropy, sat beneath the words.

**Listening, defined as prediction.** A system that listens forms expectations about what comes next and is surprised when the music departs from them. Your working hypothesis, that robots respond most to music that is unpredictable but doesn't fall into chaos, is a claim about exactly that. So M4R-36 measures, moment by moment through *All Caught Up*:

- **Surprise:** how unexpected each moment was to a predictive audio model.
- **Uncertainty:** how unsure that model was just before the moment.
- **The listener's response:** how far Qwen's internal state moves at that moment, compared with control audio.

**Hypotheses**

1. **H1 The ear hears the piece.** A predictive model finds *All Caught Up* less surprising than its own shuffled and reversed versions, and more surprising than a looped segment. The piece sits between order and chaos, and this can be measured.
2. **H2 The listener tracks the ear.** Qwen's internal state moves most at the moments the ear marks as surprising, more than chance alignment would produce and more than it does for noise with the same spectrum.
3. **H3 What it does.** Sections whose mix of surprise and uncertainty falls in the range that humans find most pleasant shift Qwen's later behavior the most.
4. **H4 What it says.** Asked about specific seconds, the model's account differs between moments that were surprising and moments that were flat, but only if H2 holds.

H3 borrows the human benchmark from a study in which ratings of chord pleasantness were predicted by an interaction between uncertainty and surprise, quantified by a machine-learning model trained on 80,000 chord progressions; chords were rated more pleasant when uncertainty was low and surprise high, or the reverse ([Cheung et al. 2019](https://pubmed.ncbi.nlm.nih.gov/31708393/)). M4R-36 asks whether a robot shows the same pattern as people do.

The design uses audio only: no MIDI, no hand-built versions. Every control is made from the audio by a script or by an AI model.

## Stimuli: one piece, made into everything else by machine

The only input you provide is the audio of each section of *All Caught Up*. One notebook (`m4r36_00_stimuli`) cuts it into windows and makes every control from that audio automatically, in a few CPU minutes.

**Windows.** Each section is cut into 20 s windows with a 10 s hop, so the whole piece is covered and every window stays under the 25–30 s point where small models lose the grid (M4R-02–05). Silence detection drops any window with more than 0.5 s of digital silence. The window's position in the section is kept as metadata.

**Six versions of every window**

| Version | Made by | What it tells us |
| --- | --- | --- |
| **Live** | The window as released | The music |
| **Reversed** | The audio played backwards | Exactly the same sounds and spectrum, but the order that expectations rely on is broken |
| **Shuffled** | Cut into 500 ms slices and reordered at random, with fixed seeds (as in M4R-14–18) | Local sound kept, longer structure destroyed, pushing toward chaos |
| **Looped** | The first 2 s repeated to fill 20 s | The most predictable end of the scale |
| **Machine continuation** | MusicGen-small is given the window's first 5 s and continues it for 15 s | What a machine *expected* to come next, made by AI from your own opening |
| **Spectrum-matched noise** | Noise shaped to the window's long-term average spectrum, loudness matched (as in M4R-32) | Spectral color with no events |

**Shared controls:** 20 s of digital silence, used as the baseline for every internal measure.

The four versions built from the same sounds (looped → live → shuffled, with reversed beside them) form an order-to-chaos scale, and none of them needs hand editing. The machine continuation is the new idea. The first 5 s are identical to your playing, and only the next 15 s differ. So the gap between what you played and what the machine expected is your human signature, measured directly.

**Open question:** how many sections *All Caught Up* has, and how long each is. If the piece runs about 10 minutes, that is roughly 60 windows × 6 versions = 360 clips.

## Study 1 — The ear: surprise and uncertainty, moment by moment

Study 1 turns *All Caught Up* into two curves, surprise and uncertainty, computed directly from the audio by a model whose only job is predicting what comes next. These curves are the ground truth that Studies 2–4 are tested against. They replace the MIDI the design no longer uses.

**The ear model.** MusicGen-small (about 300M parameters), run with no text prompt and teacher-forced on each window's EnCodec tokens (50 frames per second). It works on discrete tokens, so both quantities are exact and cheap, with no sampling needed:

- **Surprise (information content)** at frame *t* = −log₂ p(actual token | everything before it), summed over the codebooks.
- **Uncertainty (entropy)** at frame *t* = the entropy of the model's predicted distribution before the token arrives.

Both curves are smoothed to 0.5 s steps so they line up with Qwen's audio frames. The windows are scored with 10 s of preceding audio as context, so the ear keeps a memory of the piece.

**Checking the ear against a published benchmark.** The ear is accepted only if it passes the checks of the [MEX benchmark suite](https://arxiv.org/pdf/2611.01843), applied to your piece:

| MEX test | Applied to *All Caught Up* | Passes if |
| --- | --- | --- |
| RE — Repetition | Looped version vs live, plus any passages that recur within the piece | Surprise and uncertainty fall on repetition (one-tailed test, as in MEX) |
| SB — Segment boundaries | Peaks in the surprise curve vs your own section boundaries | F1 at ±1.0 s above a permutation null |
| Order-to-chaos ordering | Looped, live, reversed, shuffled | Mean surprise rises in that order (a pre-registered rank test) |

Your section boundaries are the one piece of ground truth that needs no MIDI: you already know where the sections start. MEX uses SALAMI annotations for the same purpose.

**Optional second ear:** if their weights are public at launch, the GIVT or diffusion models that MEX uses as baselines. If both ears agree on where the surprising moments are, the result does not depend on one model's quirks.

**Outputs:** `ear_curves.parquet`, holding surprise and uncertainty every 0.5 s for every window and version, plus the window-level means and the **surprise × uncertainty** interaction used in Study 3.

## Study 2 — The listener's insides

Study 2 records what happens inside Qwen while each clip plays, and asks whether its internal state moves at the moments the ear marked as surprising. It generates no text, so there is nothing to narrate, nothing to echo from a prompt and nothing to anchor on. Each clip gets one deterministic forward pass, so there are no seeds to average over.

**Model:** Qwen2-Audio-7B-Instruct in fp16, split across Kaggle's two T4s, linking back to M4R-06 through M4R-32. Qwen2.5-Omni-7B (Thinker) is an optional second listener, linking back to M4R-33–35. The prompt is the same for every clip and carries no meaning: the audio followed by "Continue."

**What is recorded per clip:** the audio-encoder output, and the hidden states at 4 decoder layers (about ¼, ½, ¾ and the last), averaged into 0.5 s steps over the audio-token positions. Confirm at load how many audio tokens the model uses per second. Also recorded: the next-token entropy (bits) at the end of the prompt, the measure used in M4R-14–18 and M4R-35.

**Measures**

| Measure | Definition | What it asks |
| --- | --- | --- |
| **State flux** | Cosine distance between consecutive 0.5 s hidden states, per layer | How far the listener moves at each moment |
| **Tracking** | Correlation between state flux and ear surprise, at lags from 0 to 1 s | Does it move when the music surprises? |
| **Decodability** | Ridge probe predicting ear surprise from hidden states, cross-validated by leaving one section out | Is surprise stored inside the model, even when it doesn't move it? |
| **Displacement** | Distance between the end-of-prompt state after the clip and after silence | How far the clip as a whole moved the model |
| **Next-token entropy** | As in M4R-14–18 | Links to earlier runs |

**How the tracking claim is tested.** The live correlation must beat two nulls. The first is a circular-shift null: 1,000 random time shifts of the surprise curve against the same flux. The second is the same analysis run on the spectrum-matched noise and on the reversed version. If tracking survives reversal, the model reacts to sound events. If it collapses, the model reacts to musical order.

**Where listening lives.** The same measures are computed separately at the encoder and at each of the four layers. Tracking that is strong in the encoder but fades by the last layer means the model hears the surprise and then loses it before it reaches the words. That would explain M4R-35, where the words could not tell a real pairing from a decoy.

## Study 3 — What listening does

Study 3 asks whether the windows that the ear finds most "pleasurable" by the human formula are the ones that change Qwen's behavior most. It uses one short, objective task with published human norms. That way the behavioral signal is cheap, and no one has to interpret it.

**Task: the Divergent Association Task ([DAT](https://pmc.ncbi.nlm.nih.gov/articles/PMC8237676)).** After the clip, the model is asked: "Name 10 nouns that are as different from each other as possible." The answer is scored with the official DAT scorer (mean semantic distance, using GloVe on CPU). The prompt never mentions the clip, and the answers are short, about 40 tokens. That leaves little room for role-bleed and keeps the runtime low.

**Design:** 60 windows × 7 conditions (the 6 versions + silence) × 5 seeds = 2,100 trials, with seeds 1–5 crossed with every window and condition. Add 300 text-only trials (no audio slot) as a check that the audio slot itself isn't what makes a difference.

**The "robot Cheung test" (H3).** For each window and seed, compute the DAT gain as the live score minus the silence score at the same seed. Then fit:

```latex
\Delta \mathrm{DAT}_{w,s} = \beta_0 + \beta_1 S_w + \beta_2 U_w + \beta_3 (S_w \times U_w) + u_{\mathrm{section}} + u_{\mathrm{seed}} + \varepsilon
```

Here S is the window's mean surprise and U its mean uncertainty, both from Study 1. The human pattern, high pleasure at low uncertainty with high surprise and the reverse, predicts that β₃ is negative. A β₃ of zero is a clean null, and it gets reported as one.

**The order-to-chaos test.** Compare mean DAT across looped, live and shuffled versions of the same windows. The inverted-U hypothesis predicts that live is highest. The reversed version separates sound from order: if reversed equals live, order doesn't matter.

**Linking the insides to behavior (mediation).** Does Study 2's displacement or tracking predict the DAT gain beyond what surprise alone predicts? If it does, the path runs music → internal change → behavior. If DAT shifts without any tracking, the audio is acting as a general disruption, not as listening.

## Study 4 — Interviews aimed at measured moments

The interviews no longer ask the model to describe the clip. They ask about specific seconds that the ear marked as either surprising or flat. Grounded theory then has to explain any differences between the accounts, and the coder doesn't know which kind of moment each account is about.

**Choosing the moments.** For each section, take the 2 highest surprise peaks and 2 flat moments (the lowest surprise with similar loudness). The same timestamps are asked about in the live, reversed and spectrum-matched-noise versions. That gives 4 moments × 3 versions per window, across 12 windows (2 per section).

**Interview guide** (each question in a fresh context with the clip attached again, so no answer can anchor the next)

1. **Moment:** "What happens at second 12 of this clip?" Only the number changes from interview to interview.
2. **Before and after:** "How does second 12 compare with the 2 seconds before it?"
3. **Naming the act:** "What word would you use for what you did with this clip?" (No words like *listen*, *feel*, *hear*, *enjoy* or *surprise* appear anywhere in the guide.)

**Sample:** 12 windows × 4 moments × 3 versions × 3 seeds = 432 interviews (1,296 answers) in round 1. Round 2 adds about 100 interviews on the codes that look most promising. Questions for round 2 are written by you or by a separate coding agent, never by Qwen.

**Analysis (Charmaz).** Initial line-by-line codes → focused codes → axial categories → a core category, with memos between rounds. Coders see only hashed IDs, never whether a moment is a peak or flat, and never the version. A second coder (you, or a different model family) codes 20% independently; keep codes with Cohen's κ ≥ 0.6.

**The quantitative test inside the qualitative strand.** For each focused code, compare how often it appears at peaks vs flat moments with a log-linear model (code × moment type × version, with seed as a stratum). An account that tracks the music shows codes that differ by moment type in the live version, and much less in the noise version. If the codes vary more by seed than by moment, that is the M4R-31 finding again: a performance of listening, not a report of it.

**Safeguards carried over:** a prompt-echo audit on 20 silence interviews before launch, and a member check with a decoy (one real emerging category beside one invented one) at the end of round 2.

## Kaggle free-tier budget

The whole study needs about 8–9 GPU-hours, under a third of one week's free quota. Every notebook fits in a single session. Current free-tier limits: two T4 GPUs with 16 GB each (the P100 option was retired on 15 September 2026), a 12-hour cap per GPU session, 20 GB of saved working storage, and a weekly allowance of typically 30 GPU-hours ([source](https://aimultiple.com/gpu-cluster)). The quota shown on your account is the one that applies.

| Notebook | Accelerator | Est. GPU time | Memory | Saves |
| --- | --- | --- | --- | --- |
| `00_stimuli`: windows, versions, AI continuations | T4 ×1 (MusicGen-small) | \~0.5 h | \~4 GB | \~360 clips, \~0.6 GB WAV |
| `01_ear`: surprise and uncertainty curves, MEX checks | T4 ×1 | \~0.3 h | \~4 GB | `ear_curves.parquet` |
| `02_insides`: hidden states and entropy | T4 ×2 (Qwen2-Audio fp16, split) | \~0.5 h | \~16 GB across 2 GPUs | \~0.5 GB of 4-layer states |
| `03_behavior`: 2,400 DAT trials | T4 ×2 | \~3 h | \~16 GB | CSV |
| `04_interviews`: about 1,300 answers in round 1 | T4 ×2 | \~3.5 h | \~16 GB | CSV |
| `05_analysis`: DAT scoring, statistics, nulls | CPU only | 0 | GloVe on disk, \~5 GB | Report and figures |

The GPU times are estimates from M4R-35's pace. Confirm them in the pilot (run order, step 2).

**Rules that keep it on the free tier**

- **fp16 split across both T4s,** never 8-bit. Quantization would change the hidden states that Study 2 measures.
- **Checkpoint every 100 trials** to `/kaggle/working` and resume from the last checkpoint. A dropped session then costs minutes, not hours.
- **Save hidden states at only 4 layers,** averaged into 0.5 s steps. Saving every layer at every token would exceed the 20 GB limit.
- **Run as saved versions** (batch mode, as in M4R-35), not as interactive sessions. Batch runs aren't stopped by the idle timeout.
- **The second listener (Qwen2.5-Omni) is optional.** It would repeat notebooks 02–04 for about 7 more GPU-hours, still within the same week.

## Predictions, statistics and run order

Each hypothesis has one primary test, fixed before the run. Nulls are reported as nulls.

| Hypothesis | Primary test | Supported if | Falsified if |
| --- | --- | --- | --- |
| H1 The ear hears the piece | MEX repetition and boundary checks; rank of surprise across looped < live < reversed, shuffled | All three checks pass at p < 0.05 | Live is not between looped and shuffled |
| H2 The listener tracks the ear | Lagged flux–surprise correlation vs the circular-shift null, then live vs noise | Above the null's 95th percentile at ≥ 1 layer, and live > noise | Live tracking matches the noise version or sits inside the null |
| H3 The robot Cheung test | β₃ in the mixed model of Study 3 | β₃ < 0 with a 95% CI excluding 0 | The CI includes 0 (a clean null) |
| H4 Accounts track moments | Code × moment-type interaction in the log-linear model, live version | Significant in live, smaller in noise | Codes vary by seed, not by moment |

**Statistics.** Mixed models with section and seed as random effects. Holm correction within each study. Permutation nulls are used wherever time series are compared. Effect sizes are reported with 95% CIs. The windows overlap by 10 s, so neighboring windows are not independent: inference is done at the section level, with block permutation by section.

**Run order**

1. **Freeze:** pre-register this page as a tagged commit in `m4r-data`, with the analysis code written in advance.
2. **Pilot (\~1 GPU-hour):** one section through notebooks 00–04. Check the timings, the prompt-echo audit, the bleed rate, and the ear's MEX checks.
3. **Ear first:** notebooks 00 → 01. If H1 fails, stop and change the ear before spending GPU time on Qwen.
4. **Listener:** notebooks 02 → 03.
5. **Interviews:** notebook 04, round 1, then coding and memos, then round 2.
6. **Integrate:** set the four results against each other. The core category from Study 4 stands only if it agrees with Study 2 or Study 3. Publish the CSVs, curves and code alongside the M4R-36 report.

The only things you need to supply are the audio files of the *All Caught Up* sections and their start times.
