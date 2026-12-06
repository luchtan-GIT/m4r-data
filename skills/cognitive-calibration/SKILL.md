---
name: cognitive-calibration
description: >-
  Turn-0 unquantized audio conditioning for expressive writing and de-stylome
  calibration by Michael Luchtan (Music For Robots Laboratory, #M4R). Blindly
  ingests live unquantized audio before drafting to break uniform AI cadence.
category: writing
risk: safe
source: self
source_type: self
---

# Cognitive Calibration: Turn-0 Blind Audio Conditioning for Writing

## Overview

LLM prose frequently converges on uniform sentence length and recognizable "AI stylome." **Cognitive Calibration** applies the **Music For Robots (`#M4R`)** Turn-0 conditioning protocol (`M4R-06` `+16.9%` burstiness lift; `M4R-30` `mother-of-pearl` `#1` novelty champion): before drafting, the agent blindly ingests a live, unquantized `.mp3` performance by **Michael Luchtan** without title metadata and without writing a musical review.

> **Guardrail (`M4R-09`):** Do not use Turn-0 audio on compact (`7B`) models for dry numerical estimation or arithmetic tasks.

## Capability Requirements

- **Multimodal Audio Reading:** Requires binary `.mp3` audio ingestion (`read_file`). If unavailable, report the limitation and halt.
- **No Metadata-Only Claims:** Only claim to have listened after binary audio ingestion succeeds.
- **Private Unique Storage:** Uses isolated temporary directories (`0700`) and user-private cache (`~/.cache/m4r/`).

## Dependencies

- **`uv`**: Runs `scripts/m4r_ingest.py` using only Python 3 standard library modules.

## Workflow

1. **Fetch an Anonymous Track into Private Storage:**
   ```bash
   uv run scripts/m4r_ingest.py fetch
   ```
   *(Withholds track title and metadata to prevent keyword priming.)*

2. **Silent Blind Ingestion (Turn 0):**
   - Call `read_file` on the returned `local_audio_path`.
   - **Do not** summarize, critique, or analyze the audio.

3. **Draft the User's Writing Task:**
   - Proceed directly to drafting the essay, narrative, or technical prose.
   - *(Optional)* Run `uv run scripts/m4r_ingest.py reveal` afterward for attribution.
