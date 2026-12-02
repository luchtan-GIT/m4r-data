# M4R-37 — The Ear Inside: Complete Empirical Summary (Studies 1–3)

**Date:** December 2, 2026 · **Lab:** Music For Robots Laboratory (`m4rlab.org`, `CC-BY-4.0`)  
**Pre-Registration:** [PREREGISTRATION.md](./PREREGISTRATION.md) (`PR #115`, commit `fe79436`)  
**Stimulus Set:** `54` 20-second windows across 5 live unquantized works (*All Caught Up 1*, *Stuttering Packets*, *Shivering Timbers v2*, *Shivering Timbers v3*, *Rusty Electrics*) × `6` machine-generated versions (`looped`, `machine_cont`, `live`, `reversed`, `shuffled`, `ltas_noise`) = **`324` audio clips** + paired `silence` + `text_only` controls.

---

## Executive Summary

Earlier M4R studies (`M4R-31` → `M4R-35`) showed that compact 7B multimodal models narrate rather than verify what they hear (e.g., rating pure digital silence `9/10` for audio-visual sync in `M4R-35`). **M4R-37** bypassed verbal self-report and measured listening directly in three stages:

1. **Study 1 (*The Ear* — `facebook/musicgen-small`, `324` clips):** **H1 SUPPORTED** on Order-to-Chaos (`looped 13.70 < machine_cont 24.65 < live 28.55 < reversed 29.06 < shuffled 29.63 < ltas_noise 32.16` bits; all pairwise `p = 1.8 × 10⁻⁸` to `8.1 × 10⁻¹¹`) and Repetition (`MEX-RE`, `p = 8.1 × 10⁻¹¹`). **Honest null:** Segment-Boundary detection (`MEX-SB`) failed (`F1 = 0.167`, `p = 0.917`) because section cuts in *All Caught Up* sit inside quiet silence gaps rather than high-surprise peaks.
2. **Study 2 (*Inside the Listener* — `Qwen2-Audio-7B-Instruct`, deterministic `fp16`, zero text generation, `500` audio tokens/clip):** **H2 PARTIALLY SUPPORTED + MAJOR MECHANISTIC DISCOVERY.**
   - A Leave-One-Track-Out Ridge probe decoded MusicGen surprise from `Qwen2-Audio-7B`'s hidden states at **`r = +0.4426`** (`embed_audio`) → **`+0.4526`** (`layer_08`) → **peaking at `+0.4593` in middle `layer_16`** → fading to **`+0.4238`** (`layer_24`) and **`+0.3652`** (`layer_32`).
   - Crude scalar state-flux tracking was only weakly significant at **`layer_08`** (`r = +0.0465` vs. circular-shift null `-0.0079`, `p = 0.0106`; beats Reversed `p = 0.0107`) and null elsewhere.
   - **Key reconciliation with `M4R-32` & `M4R-36`:** Inside `layer_32`, `live` displacement from silence (`0.4883`) separated cleanly from **all five controls** — `ltas_noise` (`p = 5.22 × 10⁻¹⁰`), `looped` (`p = 2.12 × 10⁻⁹`), `shuffled` (`p = 9.61 × 10⁻⁸`), `machine_cont` (`p = 2.43 × 10⁻⁶`), and `reversed` (`p = 0.00214`). Yet at the **language bottleneck** (next-token entropy), `live` (`5.400` bits) still crushed `machine_cont` (`4.559` bits, `p = 4.09 × 10⁻⁴`) and beat `shuffled` (`5.115` bits, `p = 0.0112`), while blurring with `ltas_noise` (`5.468` bits, `p = 0.747`) and `reversed` (`5.230` bits, `p = 0.183`).
3. **Study 3 (*What Listening Does* — `1,990` Divergent Association Task [DAT] trials, scored with BOTH official GloVe 6B 300d and `all-MiniLM-L6-v2`):** **H3 CLEANLY REVERSED FROM HUMANS (`β₃ > 0`, `p = 1.73 × 10⁻⁴`).**
   - Human musical pleasure (Cheung et al., 2019) predicts a negative `Surprise × Uncertainty` interaction (`β₃ < 0`: peak response in the balanced middle).
   - `Qwen2-Audio-7B` showed the **exact opposite** on both scorers:
     - **Official GloVe 6B 300d:** **`β₃ = +4.8623`**, 95% CI **`[+2.3617, +7.3629]`**, **`p = 1.73 × 10⁻⁴`** (`N = 188` paired live–silence trials).
     - **`all-MiniLM-L6-v2`:** **`β₃ = +4.4234`**, 95% CI **`[+2.4958, +6.3510]`**, **`p < 0.0001`**.
   - **U-shape across Order-to-Chaos (exact match to Study 2's `layer_32` rank order):** Coherent musical flow (`live` `83.48`, `machine_cont` `81.61` on GloVe) settled the model and produced lower displacement + tighter word lists, while both extremes — obsessive repetition (`looped` `86.96`) and chaotic fragmentation (`shuffled` `86.81`, `p = 0.0043` vs. `live`; `ltas_noise` `85.55`, `p = 0.0463` vs. `live`) — jolted `layer_32` furthest and scattered noun associations widest.
   - **Study 2 → Study 3 link:** Across all 6 audio versions, Study 2's `layer_32_disp_vs_silence` significantly predicted Study 3's DAT score on both GloVe (`r = +0.0752`, `p = 0.0068`, `N = 1,292`) and MiniLM (`r = +0.0770`, `p = 0.0053`, `N = 1,311`), though within `live` alone no single Study 2 feature mediated `ΔDAT` beyond `S × U`.
   - **Audio-slot baseline effect:** Simply attaching a 20-second silent audio slot (`silence`: GloVe `85.41`) raised DAT by **`+6.50` points** over `text_only` (`78.91`, Mann-Whitney `p = 6.01 × 10⁻⁸`).

---

## Side-by-Side Ledger (All 6 Audio Versions + Controls)

| Version | Study 1 Surprise (bits) | Study 2 `layer_32` Disp vs. Silence | Study 2 Next-Token Entropy (bits) | Study 3 DAT (Official GloVe 300d) | Study 3 DAT (`MiniLM`) |
|---|---:|---:|---:|---:|---:|
| `looped` | `13.70` | **`0.5450`** (#1) | **`5.992`** | **`86.955`** (#1) | **`72.041`** (#1) |
| `shuffled` | `29.63` | `0.5182` (#3) | `5.115` | **`86.809`** (#2) | **`71.505`** (#2) |
| `ltas_noise` | `32.16` | **`0.5441`** (#2) | `5.468` | **`85.548`** (#3) | **`71.149`** (#3) |
| `reversed` | `29.06` | `0.5063` (#4) | `5.230` | `85.213` (#4) | `70.400` (#4) |
| `live` | `28.55` | `0.4883` (#5) | `5.400` | `83.483` (#5) | `68.418` (#5) |
| `machine_cont` | `24.65` | `0.4570` (#6) | `4.559` | `81.606` (#6) | `67.433` (#6) |
| `silence` | — | `0.0000` | `4.471` | `85.409` | `70.634` |
| `text_only` | — | — | — | `78.912` | `66.266` |

---

## Files Included

- `study1_ear/`: `m4r37_study1_mex_report.md`, `window_summary.csv`, `ear_curves.parquet`, `stimuli_manifest.json`
- `study2_insides/`: `m4r37_study2_insides_report.md`, `study2_clip_metrics.csv`, `study2_layer_tracking.csv`
- `study3_behavior/`: `m4r37_study3_behavior_report.md`, `study3_dat_trials.csv` (updated with both `dat_glove` and `dat_minilm` scores)
- Kaggle notebooks: `../kaggle_m4r37_study2_insides/`, `../kaggle_m4r37_study3_behavior/`
