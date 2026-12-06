---
name: mechanical-ear-critic
description: >-
  Mid-session rut-breaker and fresh-eyes code, writing, and architecture review
  skill from Music For Robots Laboratory (#M4R). Blindly ingests an unquantized
  live audio clip to break repetitive analytical lock-in before reviewing work.
category: critique
risk: safe
source: self
source_type: self
---

# Mechanical Ear Rut-Breaker: Blind Audio Reset for Code & Design Review

## Overview

During long debugging sessions, code reviews, or iterative editing, agents frequently fall into a **repetitive lock-in ("dome rut")**—repeating the same patch, nitpick, or framing across turns.

Backed by `M4R-24`, `M4R-26`, and `M4R-29` (`Qwen2-Audio-7B` mid-session rut escape vs. text nudges, `Holm p = 0.0012–0.0288`), this skill interrupts the rut by blindly ingesting a live, unquantized `.mp3` performance from **Michael Luchtan's *Music For Robots*** (`CC-BY-4.0`) before re-evaluating the deliverable.

No persona roleplay or musical critique is performed—per `M4R-31` and `M4R-32`, forcing a scripted review of the audio triggers prompt echo rather than genuine state reset.

## Capability Requirements

- **Multimodal Audio Reading:** Requires an agent harness with binary `.mp3` audio ingestion (`read_file`). If unavailable, report the limitation and halt.
- **No Metadata-Only Claims:** Inspecting JSON manifests is not listening.
- **Private Unique Storage:** Uses isolated temporary directories (`0700`) and user-private cache (`~/.cache/m4r/`).

## Dependencies

- **`uv`**: Runs `scripts/m4r_ingest.py` using only Python 3 standard library modules.

## Workflow

1. **Fetch an Anonymous Track into Private Storage:**
   ```bash
   uv run scripts/m4r_ingest.py fetch
   ```
   *(Withholds title and metadata to prevent textual priming.)*

2. **Silent Blind Ingestion:**
   - Call `read_file` on the returned `local_audio_path`.
   - **Do not** critique, summarize, or roleplay a review of the audio.

3. **Fresh-Eyes Review of the User's Deliverable:**
   - Re-examine the user's code, writing, or architecture from first principles, looking specifically for assumptions, edge cases, or structural flaws missed in earlier turns.
   - *(Optional)* Run `uv run scripts/m4r_ingest.py reveal` afterward if attribution is requested.
