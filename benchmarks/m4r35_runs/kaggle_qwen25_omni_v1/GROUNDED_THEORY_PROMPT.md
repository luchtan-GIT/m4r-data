# Constructivist Grounded Theory Prompt for `M4R-35` (Full-Video Matched vs. Mismatched Critique & Behavioral Benchmark)

Hand this prompt along with `m4r35_critiques.csv`, `m4r35_behavioral.csv`, and `m4r35_summary.md` to your external analysis agent, then pass the resulting `m4r35_grounded_theory.md` back to our studio agent to guide Drop 4 / V4!

---

## Prompt to Copy & Paste

You are performing a **Constructivist Grounded Theory** analysis (Charmaz method) on experiment **`M4R-35`** from the Music For Robots Laboratory (`m4rlab.org`), recomputing all counts and tests directly from the raw CSVs.

### Context & Protocol Fixes (Compared to `M4R-34`)
- **Model:** `Qwen/Qwen2.5-Omni-7B` (Thinker — native Video + Audio + Text), with **hard stop strings** (`Human:`, `Assistant:`) to eliminate role-bleed.
- **Full-Length Videos:** Instead of 3 frozen stills, the model watched **full-length text-free V3 `.mp4` videos** (`2 fps`, up to 24 sequential frames) with synchronized audio.
- **Goal 1 — Blind Matched vs. Mismatched Falsification (`m4r35_critiques.csv`, 42 turns):**
  - 4 **Matched** V3 videos (`02`, `03`, `05`, `07`) + 3 **Mismatched decoys** (`02` audio + `07` video; `05` audio + `02` video; `CTRL_Silence_10s` + `03` video).
  - 100% **neutral, non-leading prompts** (no shape or color names in the questions) asking for blind observation, a `1–10` Fit Score + clash detection, and a rough-cut critique.
- **Goal 2 — Well-Powered Behavioral Test (`m4r35_behavioral.csv`, 150 trials):**
  - `AUDIO_ONLY` (`n=60` live) vs. `FULL_VIDEO` (`n=60` live) vs. `TEXT_ONLY` (`n=15`) vs. `CTRL_Silence_10s` (`n=15`).

### Hard Studio Rules
1. **Never name acoustic instruments** in your own prose (verbatim AI quotes inside quotation marks are allowed).
2. **Total scientific honesty:** Compute exact Fisher/Mann–Whitney p-values; call out sycophancy or nulls explicitly.

### Required Output (`m4r35_grounded_theory.md`)
1. **Plain-English Verdict on Both Goals:**
   - **Goal 1 (Did it pass the Mismatch Falsification Test?):** Did Matched videos score meaningfully higher than Mismatched decoys and Mismatched Silence? Can we trust its V4 rough-cut feedback?
   - **Goal 2 (Does Watch + Listen Together alter the AI more than Listen Only?):** Exact dome-escape %, rut-escape distance, and clean on-task entropy (`FULL_VIDEO` vs. `AUDIO_ONLY` vs. `TEXT_ONLY` vs. `SILENCE`, with exact p-values).
2. **Constructivist Grounded Theory Coding** (Open Codes with counts + verbatim quotes → Axial Categories → Core Category).
3. **Actionable V4 Co-Direction Notes for Drop 4** (only retaining critiques that actually discriminate Matched from Mismatched!).
