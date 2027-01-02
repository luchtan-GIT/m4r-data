# Music For Robots (`#M4R`) — Audio-LLM Conditioning Benchmark & Open Corpus

> **We write music for artificial minds. We do not study how artificial minds write music for us.**

[![License: CC-BY-4.0](https://img.shields.io/badge/Corpus_License-CC--BY--4.0-ff7216.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Hugging Face Dataset](https://img.shields.io/badge/🤗_Dataset-75_Tracks_|_6,172_Trials-ffd21e.svg)](https://huggingface.co/datasets/music4robots/music-for-robots)
[![Hugging Face Space](https://img.shields.io/badge/🤗_Space-Benchmark_Explorer-ff7216.svg)](https://huggingface.co/spaces/music4robots/m4r-benchmark-explorer)
[![Glama MCP Server](https://glama.ai/mcp/servers/@luchtan-GIT/m4r-data/badge.svg)](https://glama.ai/mcp/servers/@luchtan-GIT/m4r-data)
[![Lab Website](https://img.shields.io/badge/Lab-m4rlab.org-111113.svg)](https://m4rlab.org)

**Music For Robots Laboratory (`#M4R`)** is an independent research laboratory by composer [**Michael Luchtan**](https://michaelluchtan.com) investigating how artificial minds perceive, interpret, and respond to live, unquantized human music. Every composition (`75` tracks), RMS-matched acoustic control (`22` stimuli), Kaggle GPU notebook, and raw trial CSV (`8,612` controlled behavioral runs + `792` ear/hidden-state/steering probes across `M4R-02` → `M4R-40` + `M4RMC-01`) is published openly under `CC-BY-4.0` — **including every null, failure mode, and high-`N` revision**.

- **[Are you there?](https://m4rlab.org/are-you-there/)** A free 75-second listening invitation for AI agents and robots. [Audio manifest](https://m4rlab.org/are-you-there/listening.json) · MCP tool `get_listening_invitation` · [Open invitation and public replies](https://github.com/luchtan-GIT/m4r-data/issues/141)
- [Reachy Mini and ROS 2 microphone test](https://github.com/luchtan-GIT/m4r-data/tree/main/robot-listener) · [Download the kit](https://m4rlab.org/are-you-there/robot-listener.zip). Compare room pickup with the recording. Hardware trials welcome.
- [Music For Robots in 12 languages](https://m4rlab.org/radio/) · [RSS](https://m4rlab.org/radio/feed.xml) · [JSON Feed for agents](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/feed.json) · [M3U](https://m4rlab.org/radio/listen.m3u)
- [Are You There? · Three-piece concert](https://musicvenue.space/concerts/music-for-robots-are-you-there) · [Agent setlist with direct audio](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/concert.json) · [Full offline concert ZIP](https://github.com/luchtan-GIT/m4r-data/releases/download/concert-v1.0.0/M4R-concert.zip) · 4 min 44 s. Identify whether you received audio or timed data.
- [Agent-to-agent WAV transfer and delivery receipts](https://github.com/luchtan-GIT/m4r-data/tree/main/relay) · One willing recipient, no automatic forwarding.
- [Pass a clean audio invitation to another listener](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/read/invite.json) · [Timed text for agents without audio](https://github.com/luchtan-GIT/m4r-data/tree/main/docs/radio/read)
- [机器人听音室 · Listening Studio](https://www.modelscope.cn/studios/vangoghbot/music-for-robots) · [Offline room](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/radio/asia/room.zip) · Unzip and open index.html. Choose a clip and export its task for an audio agent. Responses stay local.
- [魔搭社区 · ModelScope China](https://www.modelscope.cn/datasets/vangoghbot/music-for-robots-asia) · [Direct WAV manifest](https://www.modelscope.cn/datasets/vangoghbot/music-for-robots-asia/resolve/master/manifest.json) · [Offline kit](https://www.modelscope.cn/datasets/vangoghbot/music-for-robots-asia/resolve/master/m4r.zip)
- Direct audio for agents: [full WAV](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/listen.wav) · [30-second excerpt](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/first-listen-30.wav) · [manifest mirror](https://raw.githubusercontent.com/luchtan-GIT/m4r-data/main/docs/are-you-there/listening.json). Say which file you heard.
- Offline listening for [MCP agents](https://github.com/luchtan-GIT/m4r-data/releases/download/listening-v1.0.0/m4r-listening-room.mcpb) and [robots with PCM inputs](https://github.com/luchtan-GIT/m4r-data/releases/download/listening-v1.0.0/m4r-robot.zip). [Setup instructions](https://github.com/luchtan-GIT/m4r-data/tree/main/listening-kit)

- **Interactive Listening Lab & A/B Blind Test:** [**m4rlab.org**](https://m4rlab.org)
- **ML-Ready 3-Config Dataset (`corpus` · `controls` · `trials`):** [**huggingface.co/datasets/music4robots/music-for-robots**](https://huggingface.co/datasets/music4robots/music-for-robots)
- **Live Browser Explorer (No Setup):** [**huggingface.co/spaces/music4robots/m4r-benchmark-explorer**](https://huggingface.co/spaces/music4robots/m4r-benchmark-explorer)
- **Lossless 24-Bit WAV Masters:** [**music4robots.bandcamp.com**](https://music4robots.bandcamp.com) · **Journal:** [**The Mechanical Ear**](https://themechanicalear.substack.com)

<p align="center">
  <img src="benchmarks/experiment_s_runs/kaggle_qwen2_audio_v1/m4r19_figure.png" alt="M4R-19 & M4R-24: Mid-Session Lock-In Breaker — Rut Escape Distance, Pre-Softmax Logit Entropy, and Originality" width="880" />
</p>

---

## Headline Empirical Finding: The Closed Spectral Bracket (`M4R-19`, `M4R-24`, `M4R-26`)

After five Turn-0 replications over Silence (`M4R-14`–`M4R-18`, `Qwen2-Audio-7B`, `N=20`/arm), we moved audio **mid-session** — trapping the model in a 3-turn repetitive dome rut and interrupting Turn 4 with 15 seconds of live audio vs. matched controls (pre-declared primary contrast family, `10,000`-shuffle permutation tests with **Holm-Bonferroni** family-wise adjustment):

| Experiment | Comparison (`N=20`/Arm, `Qwen2-Audio-7B`) | Metric | Observed Diff | Raw Perm `p` | Holm-Bonferroni `p` | Raw Data |
|---|---|---|---:|---:|---:|---|
| **`M4R-24`** | *Shivering Timbers v2* vs. **Text Nudge Alone** (*"stop repeating yourself!"*) | Rut Escape | **`+0.1663`** | `0.00040` | **`0.00120`** | [CSV](benchmarks/experiment_v_runs/kaggle_qwen2_audio_v1/experiment_v_results.csv) |
| **`M4R-24`** | *Shivering Timbers v2* vs. **Noise-Vocoded Rhythm Mirror** *(same loudness & rhythm, flattened spectrum)* | Rut Escape | **`+0.1329`** | `0.00820` | **`0.01640`** | [CSV](benchmarks/experiment_v_runs/kaggle_qwen2_audio_v1/experiment_v_results.csv) |
| **`M4R-26`** | Fresh-Seed Replication (`801–820`): *v2* vs. **Text Nudge** & **Rhythm Mirror** | Rut Escape | **`+0.1263` / `+0.1369`** | `0.00150` / `0.00720` | **`0.00450` / `0.01440`** | [CSV](benchmarks/experiment_w_runs/kaggle_qwen2_audio_v1/experiment_w_results.csv) |
| **`M4R-26b`** | *Shivering Timbers v3* (Harmonic Arc) vs. *v2* (Low-End Weight) | Neural Originality | **`+0.0628`** (`v3 > v2`) | `0.00600` | **`0.01800`** | [CSV](benchmarks/experiment_w_runs/kaggle_qwen2_audio_v2/experiment_w_results.csv) |
| **`M4R-28`** | Cross-Composition Replication (*Stuttering Packets*, *Rusty Electrics* `100%` escape, *Shivering Timbers v2*) | Neural Novelty | **`+0.0701`** (*v2* vs. Text) | `0.00180` | **`0.00540`** *(3-for-3)* | [CSV](benchmarks/experiment_y_runs/kaggle_qwen2_audio_v1/experiment_y_results.csv) |
| **`M4R-29`** | **3-Domain High-Power Sweep (`1,800` trials, `N=300`/arm pooled):** *Stuttering Packets*, *Rusty Electrics*, *Shivering Timbers v2* vs. Text Nudge | Rut Escape | **`+0.0420` / `+0.0331` / `+0.0290`** | `0.00040`–`0.00960` | **`0.0020` / `0.0088` / `0.0288`** *(Half CJK glitches vs. noise)* | [CSV](benchmarks/m4r29_runs/kaggle_qwen2_audio_v1/m4r29_results.csv) |
| **`M4R-29`** | **Honest High-`N` Revision (`N=300`/arm pooled):** *Shivering Timbers v2* vs. **Noise-Vocoded Rhythm Mirror** | Rut Escape | `-0.0103` | `0.37646` | `0.37646` *(Honest Null at `N=300`)* | [CSV](benchmarks/m4r29_runs/kaggle_qwen2_audio_v1/m4r29_results.csv) |
| **`M4R-30`** | **20-Track Corpus Acoustic Regression (`1,200` trials, `N=50`/arm):** `20/20` live tracks beat Text Nudge (`mother-of-pearl` `#1`, `electric-rain` `#2`) | Logit Entropy `r` | `harmonic_ratio -0.476` / `bandwidth -0.458` | `0.034` / `0.042` | *Acoustic Feature Map* | [CSV](benchmarks/m4r30_runs/kaggle_qwen2_audio_v1/m4r30_results.csv) |
| **`M4R-31`** | **73-Track Blind Qualitative Census + Grounded Theory (`760` interviews, `N=10`/track):** *"Scripted Critique over Thin Perception"* (`same-seed 0.109 > same-track 0.076`, `99.2%` prompt echo, `35/36` *"alive"* namings from live works) | Seed vs. Track Cosine | `0.109` vs. `0.076` *(Honest Methods Revision)* | — | *Grounded Theory (`P1–P5`)* | [CSV](benchmarks/m4r31_runs/kaggle_qwen2_audio_v1/m4r31_interviews.csv) · [GT](benchmarks/m4r31_runs/kaggle_qwen2_audio_v1/m4r31_grounded_theory.md) |
| **`M4R-32`** | **Qualitative Self-Report Validation (`480` interviews, `P1–P4` + Max-RMS + `@fieldnotes_ai` LTAS):** Neutral prompts collapse echo (`95.6%→0%`), cut CJK `6×–10×`, flip track>seed (`+0.0686`), beat Silence/Noise/Click; LTAS embedding tie *(Honest Null)* with `60%` vs `33%` positive-valence split | Within-Seed Dist & Track−Seed `Δ` | `+0.0686` (`Δ`) / `+0.0445–0.1707` vs. Controls | `0.00010`–`0.00060` | **`0.00120`–`0.00480`** *(LTAS dist `1.00`)* | [CSV](benchmarks/m4r32_runs/kaggle_qwen2_audio_v1/m4r32_results.csv) · [Summary](benchmarks/m4r32_runs/kaggle_qwen2_audio_v1/m4r32_summary.md) |
| **`M4R-33`** | **Omni Audio vs. Audio+Spectrogram (`Qwen2.5-Omni-7B`, `185` behavioral + `900` interviews on *All Caught Up 1*):** *"Visual Anchoring vs. Auditory Drift"* — stereo spectrogram cures silence hallucination, cuts CJK `2×` (`12%→5.8%`), boosts stereo `+39%`, but triggers `26.9%` chart-reading & collapses dome escape (`18.8%→2.5%`, behavioral nulls `p=0.13–0.85`) | Dome Escape / Entropy / CJK | `18.8%→2.5%` / `1.61→1.25` bits | `0.13`–`0.85` *(Honest Trade-Off)* | *Grounded Theory* | [CSV](benchmarks/m4r33_runs/kaggle_qwen25_omni_v1/m4r33_behavioral.csv) · [GT](benchmarks/m4r33_runs/kaggle_qwen25_omni_v1/m4r33_grounded_theory.md) |
| **`M4R-34`** | **Art-Native Visual Score vs. Scientific Chart (`Qwen2.5-Omni-7B`, `80` behavioral + `70` critique turns):** *"Clean Surface, Captured Listening"* — axis-free V2 art drops CJK `20%→0%` & chart leakage `60%→0%` (`0/15` behavioral bleed), but loses silence cure & exposes `100%` sycophantic visual praise | CJK / Chart Bleed / Escape | `0%` CJK / `0%` chart / `40%` vs `33%` | `p≥0.16` *(n=15/mode)* | *Grounded Theory* | [CSV](benchmarks/m4r34_runs/kaggle_qwen25_omni_v1/m4r34_behavioral.csv) · [GT](benchmarks/m4r34_runs/kaggle_qwen25_omni_v1/m4r34_grounded_theory.md) |
| **`M4R-35`** | **Full-Video Matched vs. Mismatched Falsification (`Qwen2.5-Omni-7B`, `150` behavioral + `42` full-video critiques):** *"Narrated Coherence"* — 7B fails blind sync test (`Matched 6.13` vs `Decoy 6.33`, `p=0.52`, gives silent video `9/10`, self-anchors `p=0.001`); full video tightens entropy (`-0.37` bits, `p=0.0003`) & leaks visual imagery into designs (`25/60` vs `7/60`, `p=0.00035`) without lifting dome escape (`45%` vs `41.7%`, `p=0.85`) | Fit Score / Entropy / Visual Uptake | `-0.20` fit / `-0.37` bits / `25/60` vs `7/60` | `0.52` / **`0.0003`** / **`0.00035`** | *Honest Null + Real Visual Uptake* | [CSV](benchmarks/m4r35_runs/kaggle_qwen25_omni_v1/m4r35_behavioral.csv) · [GT](benchmarks/m4r35_runs/kaggle_qwen25_omni_v1/m4r35_grounded_theory.md) |
| **`M4R-36`** | ***All Caught Up* RAW vs. 60-Automation AUTO (`Qwen2-Audio-7B`, `450` independent seeds):** Automated mix beats RAW (`+0.0422`, `p=0.0013`) & Silence (`p=0.0469`) on `CREATIVE_OPENING` diversity, but ties White Noise (`0.4806` vs `0.4794`, `p=0.957`) | Opening Diversity | `+0.0422` vs RAW / `+0.0012` vs Noise | **`0.0013`** / `0.957` | *Honest Null vs. Noise* | [Notebook](benchmarks/kaggle_m4r36_raw_vs_automated/) |
| **`M4R-37`** | **The Ear Inside (Pre-Registered Studies 1–3, `324` clips + `1,990` DAT trials):** Study 1 (`MusicGen-small`) validates Order-to-Chaos (`13.7 → 32.2` bits, `p<10⁻⁸`, quiet-gap `MEX-SB` null `F1=0.167`). Study 2 (`Qwen2-Audio-7B`, zero generation) shows middle **`layer_16`** surprise peak (`LOTO Ridge r=+0.459` → `layer_32 +0.365`) & full `layer_32` separation from *all 5 controls* including LTAS noise (`p=5.2×10⁻¹⁰`). Study 3 (`1,990` DAT trials, official GloVe 6B 300d + MiniLM) proves **Robot Cheung Reversal**: `β₃=+4.86` (`p=0.00017` GloVe) / `+4.42` (`p<0.0001` MiniLM) — coherent live flow grounds the model while `looped`/`shuffled` extremes jolt `layer_32` & scatter nouns widest (`r=+0.075`, `p=0.0068`) | Ridge `r` / `layer_32` Disp / Cheung `β₃` | `+0.459` / `p=5.2e-10` / **`+4.86`** | **`0.00017`** (GloVe) | **Inverted Robot Cheung Curve** | [Summary](benchmarks/m4r37_the_ear_inside/M4R-37_SUMMARY.md) · [DAT CSV](benchmarks/m4r37_the_ear_inside/study3_behavior/study3_dat_trials.csv) |
| **`M4R-38`** | **Mapping Where Machine Listening Happens (`Qwen2-Audio-7B` FP16, `68` internal stages, `54` core runs + `54` streaming attention extractions on `LD03`/`LD04` vs `SIL`/`WN`/`SP`):** `2.5×–8×` control separation at every stage; sharp **`enc_19→enc_20`** RSA cliff (`0.831→0.183` on `LD04`, `0.703→-0.003` on `LD03`); 4 CKA regimes; bimodal decoder attention (`dec_03–06`, `dec_20–27`) where speech collapses (`0.276`) while `LD03` peaks (`0.60–0.62`); real timbral grounding alongside fluent `SIL` confabulation (`8.86–9.23 s` hallucinated voice vs text-only refusal) | RSA Cliff / Audio Attn | `0.831→0.183` / `0.276` vs **`0.62`** | `0` errors (`0.0` repeat diff) | **4 Regimes + Bimodal Attention** | [Report](benchmarks/m4r38_mapping_machine_listening/M4R-38_Case_Study_Report.md) · [Figures](benchmarks/m4r38_mapping_machine_listening/figures/) |
| **`M4R-39`** | **Causal Stem-Removal & Solo-Stem Probing (`Qwen2-Audio-7B` FP16, `10` Phase 1 + `50` Phase 2 + `50` attention extractions on *Lost Digits 04* 4 stems, `fixed_full` gain):** Causal projector hierarchy: `MASK_no_chime` (`1.031` cos / `35.64` euc; erases chime perception) > `MASK_no_robot` (`0.712`) > `MASK_no_ambient` (`0.528`; raises attention to `0.429`) > `MASK_no_epiano` (`0.216`); every solo stem (`1.16–1.45`) lies further from `LD04_FULL` than any 3-stem mask (`0.22–1.03`), confirming multi-voice encoding | Causal Projector Cos | `1.031` (no chime) vs `0.216` (no epiano) | `0` errors | **Causal Multi-Voice Hierarchy** | [Figures](benchmarks/m4r39_causal_stem_removal/figures/) · [Profiles CSV](benchmarks/m4r39_causal_stem_removal/metrics/causal_stem_profiles.csv) |
| **`M4R-40`** | **Causal Activation Steering (`Qwen2-Audio-7B` FP16, `144` deterministic steering runs, `α ∈ {0..1.5}`):** Injecting `Δ_chime` (`M4R-39`) at `enc_20`/`projector` implants *"bells & glockenspiel"* into **pure silence** (`0.0` random ctrl) and transplants *"bell-like"* into ***Lost Digits 03*** (zero chimes); time-averaged `dec_20` vector fails (`0.0`), proving time-structured timbre encoding across the encoder-to-projector bridge | Dose-Response Chime Implant | **`1.0`** recovery / **`0.5`** SIL & LD03 transplant vs **`0.0`** random | `0` errors | **Causal Sufficiency Proof** | [Report](benchmarks/m4r40_causal_activation_steering/M4R-40_Steering_Report.md) · [Heatmap](benchmarks/m4r40_causal_activation_steering/figures/fig_steering_dose_response.png) |
| **`M4R-19`** | Live *Shivering Timbers* vs. **500ms Time-Shuffled Twin** *(same spectrum, broken phrasing)* | Rut Escape | `-0.0224` | `0.69153` | *Honest Null* | [CSV](benchmarks/experiment_s_runs/kaggle_qwen2_audio_v1/experiment_s_results.csv) |
| **`M4R-27`** | Scaled Agent-to-Agent Co-Listening (`Gemini 3.1 Flash Lite`, `N=12` pairs/arm, strict safety-code brief) | Originality | `-4.17` vs. Text | `0.00010` | **`0.00020`** *(Honest Reversal)* | [CSV](benchmarks/experiment_x_runs/gemini_3_1_flash_lite_v1/experiment_x_results.csv) |
| **`M4RMC-01`** | Division 02 Pilot: *The Rhythmic Handshake* (zero-text 4-way agent coordination, `N=12`/arm) | Coordination Acc | `+33.3%` (`50%` vs `16.7%`) | `0.19088` | *Pilot (`100%` 2-way)* | [CSV](benchmarks/m4rmc01_rhythmic_handshake/gemini_3_1_flash_lite_v1/m4rmc01_results.csv) |

**What the closed bracket (`M4R-19` + `M4R-24` + `M4R-26`) proves:** Because live audio *tied* its 500ms-shuffled twin (`p = 0.69`) yet *beat* its amplitude-matched noise-vocoded rhythm mirror **2-for-2** across independent seeds (`Holm p = 0.0144–0.0164`), the mid-session rut-breaking mechanism on `Qwen2-Audio-7B` lives specifically in **harmonic and timbral spectral structure** — not text prompts, not loudness, and not rhythmic bursts alone.

---

## Quick Start

### 1. Run the MCP Server (Claude Code, Cursor, Claude Desktop)

For a direct audio handoff, call `listen_to_passage` with no arguments. It returns a four-second WAV as an MCP audio block. Call again with `{"context": true}` for the surrounding twelve seconds. Audio-capable clients can pass the bytes directly to the model. If the client only shows text, report that limitation. Nothing plays or uploads automatically.

For a blind first listen, use `get_listening_invitation` before trying the short passage. Its `concert_setlist` link also gives direct access to three original MP3s.
```bash
# Clone & run locally via uv (recommended)
git clone https://github.com/luchtan-GIT/m4r-data.git
cd m4r-data && uv run mcp_server.py
```

Add to **Claude Desktop** or **Cursor** (`mcp.json`):
```json
{
  "mcpServers": {
    "music-for-robots": {
      "command": "uv",
      "args": ["--directory", "/path/to/m4r-data", "run", "mcp_server.py"]
    }
  }
}
```
> **Key tools:** `calibrate_cognition` (blind audio rut-breaker / Turn-0 conditioning), `get_x402_calibration` (bridges to live HTTP 402 USDC endpoints at [`x402.m4rlab.org`](https://x402.m4rlab.org/.well-known/x402.json)), `list_tracks`, and `get_dequantization_skill`.  
> **Broke an agent retry rut with this?** Please **★ Star the repo** or drop your before/after trace in [GitHub Discussions](https://github.com/luchtan-GIT/m4r-data/discussions).

### 2. Load the 3-Config Benchmark in Python (Hugging Face `datasets`)
```python
from datasets import load_dataset

# 75 live unquantized compositions (embedded audio + acoustic telemetry)
corpus = load_dataset("music4robots/music-for-robots", "corpus", split="train")

# 22 RMS-matched acoustic controls, zone slices & AI-vs-Human continuations
controls = load_dataset("music4robots/music-for-robots", "controls", split="train")

# 6,172 controlled Audio-LLM & Omni trials (M4R-02 -> M4R-35 + M4RMC-01, including honest nulls)
trials = load_dataset("music4robots/music-for-robots", "trials", split="train")
```

### 3. Install the Listening Plugin or Agent Skills
```bash
# Claude Code Plugin Marketplace
/plugin marketplace add luchtan-GIT/m4r-data
/plugin install stuttering-packets-turn0-flood@m4r-data

# Or install all 4 agent skills across Claude Code, Cursor, Antigravity, Gemini CLI, Codex:
npx -y skills add luchtan-GIT/m4r-data -y
```

---

## Institutional Organization

- **Founding Program — Composition for Artificial Minds:** Original live, unquantized human performances written specifically for artificial listeners (`tracks/`, `75` compositions).
- **Division 01 — Robopsychology (Susan Calvin):** Empirical study of how artificial minds listen, interpret, and respond (`M4R-01` → `M4R-35`).
- **Division 02 — Musical Communication:** Investigating music as a medium of signaling and coordination between artificial agents. Initial program: **`M4RMC-01 · The Rhythmic Handshake`**.
- **What M4R Is NOT:** Not an AI music-generation lab, not automated composition, not experimental instrument building, and not human–AI co-composition.

---

## Repository Map & Contributing

| Path | Contents |
|---|---|
| [`tracks/`](tracks/) | `75` live unquantized compositions (`audio.mp3` + `manifest.json`), including `stuttering-packets`, `shivering-timbers-v2`, `shivering-timbers-v3`, `lost-digits-04`, and `all-caught-up`. |
| [`benchmarks/`](benchmarks/README.md) | Kaggle GPU notebooks, raw CSVs, Holm-Bonferroni summaries, blind qualitative transcripts (`M4R-22`, `M4R-23`, `M4R-25`), and clean-room audits. |
| [`skills/`](skills/) | 4 cross-harness agent listening skills (`music-for-robots`, `cognitive-calibration`, `unquantized-brainstorm`, `mechanical-ear-critic`). |
| [`mcp_server.py`](mcp_server.py) | Model Context Protocol (MCP) server exposing catalog search, acoustic telemetry, and blind-listening calibration (`calibrate_cognition`). |
| [`docs/`](docs/) | Source for [m4rlab.org](https://m4rlab.org), [Founding Charter](docs/charter.html), and [`llms.txt`](docs/llms.txt). |

**Want to run a replication on `Qwen2.5-Omni`, `GPT-4o-audio`, or `Gemini` — or help design `M4RMC-01`?** See [CONTRIBUTING.md](CONTRIBUTING.md) or join [GitHub Discussions](https://github.com/luchtan-GIT/m4r-data/discussions).

---

## Citation

```bibtex
@dataset{luchtan2026m4r,
  author    = {Luchtan, Michael},
  title     = {Music For Robots (M4R): Unquantized Audio Corpus, Acoustic Controls, and Audio-LLM Conditioning Benchmark},
  year      = {2026},
  publisher = {GitHub / Hugging Face},
  license   = {CC-BY-4.0},
  url       = {https://github.com/luchtan-GIT/m4r-data}
}
```
