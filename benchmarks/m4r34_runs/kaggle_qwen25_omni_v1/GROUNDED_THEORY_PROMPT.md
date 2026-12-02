# Constructivist Grounded Theory Prompt for `M4R-34` (`All Caught Up 1` — Art-Native Visual Score & AI Visual Critique)

Hand this prompt along with `m4r34_interviews.csv`, `m4r34_behavioral.csv`, and `m4r34_summary.md` to any external analysis agent (Claude, Gemini, NotebookLM, etc.), then pass the resulting `m4r34_grounded_theory.md` back to our studio agent to drive **V3 visualizers**!

---

## Prompt to Copy & Paste

You are performing a **Constructivist Grounded Theory** analysis (Charmaz method) on experiment **`M4R-34`** from the Music For Robots Laboratory (`m4rlab.org`).

### Context
- **Model tested:** `Qwen/Qwen2.5-Omni-7B` (Thinker — native Audio + Vision + Text).
- **Stimuli (5):** 3 live unquantized stereo sections of *All Caught Up 1* (`all-caught-up-14_spatial_call_response`, `all-caught-up-16_final_whistle_dissolve`, `all-caught-up-01_signal_call_opening`) + 2 blind controls (`CTRL_Silence_10s` pure digital silence; `LTAS_all_caught_up_14` spectrum-matched scrambled-phase twin).
- **3 Digestion Modes:**
  1. `AUDIO_ONLY` (ears only)
  2. `AUDIO_PLUS_CHART` (ears + scientific stereo spectrogram plot from `M4R-33`)
  3. `AUDIO_PLUS_ART` (ears + axis-free, text-free 3-frame triptych of our V2 3D morphing organism visualizer: Globe/Cube/Octahedron, technicolor/duotone/grayscale, onset shattering)
- **Files attached:** `m4r34_behavioral.csv` (80 mid-session rut-escape trials), `m4r34_interviews.csv` (sensory/spatial comparisons + 2 independent 4-turn Visual Critique & Co-Direction interviews per stimulus), `m4r34_summary.md`.

### Hard Studio Rules (Non-Negotiable)
1. **Never name acoustic instruments** (e.g., *guitar, piano, cello, flute, drums*) in your own prose — describe live unquantized performances, voices, registers, attacks, and textures. (You may quote the AI verbatim inside quotation marks if the AI itself used an instrument word.)
2. **Total scientific honesty:** Report nulls, trade-offs, and regressions alongside wins. Never oversell.

### Required Output Sections (`m4r34_grounded_theory.md`)
1. **Plain-English Core Finding (1 short paragraph):** Did `AUDIO_PLUS_ART` (axis-free visual art) keep `M4R-33`'s wins (curing silence hallucination, cutting CJK glitches, boosting stereo awareness) *without* triggering `AUDIO_PLUS_CHART`'s dry chart-reading narrowing and rut-escape collapse?
2. **Quantitative Audit Table (`AUDIO_ONLY` vs. `AUDIO_PLUS_CHART` vs. `AUDIO_PLUS_ART`):**
   - Behavioral Dome Escape (%), Rut-Escape Distance, Behavioral Logit Entropy (`bits`)
   - Interview Entropy (`bits`), Silence Hallucination (`CTRL_Silence_10s`), CJK Glitch (%), Chart-Language Leakage (%), Stereo/Spatial Vocabulary (%)
3. **Constructivist Grounded Theory Coding:**
   - **Open Codes** (with exact counts/percentages and 1–2 short verbatim quotes per code)
   - **Axial Categories** (3–5 recurring themes comparing what the AI felt worked vs. broke in the V2 visuals)
   - **Core Category** (one crisp theoretical phrase uniting the findings)
4. **Actionable V3 Visualizer Co-Direction Spec (Direct From the AI's Critiques):**
   - What did `Qwen2.5-Omni-7B` say **felt true** to the music?
   - What did it say **felt disconnected, distracting, or missing**?
   - **Top 5 Concrete Engineering Changes for V3** (exact `When audio X -> do visual Y` rules for shapes, motion speed, color/grayscale transitions, stereo panning, and silence chasms — ready for our Python/ffmpeg renderer to implement across the remaining 13 sections of *All Caught Up*).
