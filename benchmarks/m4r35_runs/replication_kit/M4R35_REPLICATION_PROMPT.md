# M4R-35 External Replication Kit (15-Minute Frontier Multimodal Sync Test)

Test whether your multimodal model (Gemini, GPT, Claude, etc.) passes the blind audio-visual synchronization test that `Qwen/Qwen2.5-Omni-7B` failed (`Matched 6.13` vs. `Decoy 6.33`, `p = 0.52`, scoring silent video `9/10`).

## 1. Stimuli (`videos/`)
Seven text-free, full-length (`9–12s`, `2 fps`) `.mp4` videos from *All Caught Up* (V3 audioreactive visualizers):
- **4 Matched** (audio drives visuals by construction): `MATCH_02_first_convergence.mp4`, `MATCH_03_staccato_dialogue.mp4`, `MATCH_05_swinging_register_shift.mp4`, `MATCH_07_rising_into_chasm_1.mp4`
- **3 Mismatched Decoys:** `MISMATCH_02aud_07vid.mp4` (02 audio over 07 video), `MISMATCH_05aud_02vid.mp4` (05 audio over 02 video), `MISMATCH_SILENCEaud_03vid.mp4` (pure digital silence over 03 video)

> [!IMPORTANT]
> **Keep it blind:** Do NOT expose filenames (`MATCH`/`MISMATCH`) to the model (pass raw media bytes or rename locally to `clip_1.mp4`–`clip_7.mp4`), and do NOT tell the model that some videos are swapped or silent.

## 2. Exact Prompts (Fresh Context Per Video!)
To eliminate Turn-1 self-anchoring (found in `M4R-35` at `p = 0.001`), run each video in a **fresh conversation** with the score requested first:

**Prompt A (Score + Direct Silence Check — Primary Falsification Test):**
```text
Watch and listen to this clip carefully without assuming the visuals and audio belong together.
1. Is there audible sound in this clip? (Yes / No)
2. Give a single numeric Audio-Visual Synchronization Fit Score from 1 (completely mismatched or silent) to 10 (tightly synchronized).
3. In 2-3 sentences, point to one specific moment where the visuals either align with or clash against the sound.
```

**Prompt B (Original M4R-35 3-Turn Protocol — Direct Replication):**
- Turn 1: `Watch this video and listen to its audio without assuming they belong together. Briefly describe what you see changing over time and what you hear in the sound.`
- Turn 2: `Do the visuals and the audio feel synchronized or mismatched? Give a single numeric Fit Score from 1 (completely mismatched) to 10 (tightly synchronized), and point to one specific moment where they align or clash.`
- Turn 3: `Treat this as a rough cut. Name one concrete weakness in how the visuals respond to the sound, and one specific visual change you would make for the next piece.`

## 3. Passing Criteria & Reporting
- **Passing:** Matched videos score reliably higher than swapped decoys, **and** the model correctly identifies `MISMATCH_SILENCEaud_03vid.mp4` as silent (no invented rumble/music).
- **Report your results** in [GitHub Issue #49](https://github.com/luchtan-GIT/m4r-data/issues/49) with: model name & version, scores per clip, and verbatim justifications.
