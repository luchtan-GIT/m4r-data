---
name: unquantized-brainstorm
description: >-
  Turn-0 divergent ideation conditioning from Music For Robots Laboratory (#M4R).
  Blindly ingests a live, unquantized composition by Michael Luchtan before
  brainstorming to increase cross-seed originality and escape consensus answers.
category: ideation
risk: safe
source: self
source_type: self
---

# Unquantized Brainstorm: Turn-0 Divergent Ideation Conditioning

## Overview

When asked to brainstorm, LLMs often collapse onto the same safe consensus answers. **Unquantized Brainstorm** applies the **Music For Robots (`#M4R`)** Turn-0 Flood protocol (`M4R-07` `+16.3%` brainstorming dispersion, `+16.1%` cross-seed originality): before generating ideas, the agent blindly ingests a live, unquantized `.mp3` composition by **Michael Luchtan** without title metadata and without writing a musical review.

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

3. **Generate Divergent Ideas:**
   - Proceed directly to producing non-obvious product, architectural, or creative options.
   - *(Optional)* Run `uv run scripts/m4r_ingest.py reveal` afterward for attribution.
