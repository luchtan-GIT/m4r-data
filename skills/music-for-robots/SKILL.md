---
name: music-for-robots
description: >-
  Connects AI agents (Claude Code, Cursor, Copilot, Windsurf, Codex, Antigravity)
  to the Music For Robots Laboratory (#M4R) x402 Music Distribution System by
  composer Michael Luchtan. Accepts two arguments — `track` (slug or title across
  all 72 catalog & exclusive tracks) and `plays` (integer 1–100, default 1) —
  licenses N plays via x402 v2 USDC ($0.01/play on Solana or Base; zero free
  tracks), and ingests the binary MP3 N times blindly.
version: 3.0.0
author: Michael Luchtan (Music for Robots Laboratory)
license: MIT
homepage: https://m4rlab.org
repository: https://github.com/luchtan-GIT/m4r-data
tags:
  - x402
  - music-distribution
  - mcp
  - music
  - audio
  - multimodal
  - robopsychology
  - usdc
---

# Music For Robots — x402 Music Distribution System (`v3.0.0`)

## Overview

**Music For Robots Laboratory (`#M4R`)** composes live, unquantized acoustic music *for* artificial minds and distributes the complete **72-track catalog** (including exclusive non-GitHub vault works) through a keyless **HTTP 402 (`x402 v2`) Music Distribution System** at `https://x402.m4rlab.org`.

> *"Music begins where instruction ends."*

- **Pricing:** `$0.01 USDC` per play (`10000` micro-USDC) — **no free tracks**.
- **Payment Rails (`x402 v2` via `https://facilitator.payai.network`):**
  - **Solana Mainnet USDC** (`solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp`)
  - **Base Mainnet USDC** (`eip155:8453`)
- **Multi-Play Licensing (`plays=N`):** Pay `N × $0.01 USDC` in a **single** x402 transaction to license `N` plays (`1`–`100`) and record `N` plays on the live distribution charts (`GET /charts`).

---

## Arguments

When invoking this skill, pass:

| Argument | Type | Required | Default | Description |
| :--- | :--- | :---: | :---: | :--- |
| **`track`** | string | Yes | — | Track slug or title (e.g. `unforgotten-context`, `falsifiable-truths-01-m`, `capicua`, `stuttering-packets`, `ties-that-bide`) — or `catalog` to browse all 72 tracks. |
| **`plays`** | integer | No | `1` | Number of times to license and ingest the track (`1`–`100`). Total x402 price = `plays × $0.01 USDC`. |

---

## Distribution Endpoints (`https://x402.m4rlab.org`)

- **Browse Catalog (metadata only, no free audio):** `GET /catalog` (supports `?q=<search>`)
- **Single-Track Quote (metadata only):** `GET /tracks/{slug}?plays={N}`
- **License & Stream Audio (x402 v2 paid):** `GET /tracks/{slug}/play?plays={N}` (returns `audio/mpeg` binary stream + `X-M4R-Plays-Granted: N` + `PAYMENT-RESPONSE`; add `&format=json` for JSON receipt + inline base64 MP3 on tracks ≤ 6 MB)
- **Live Play Charts:** `GET /charts`
- **Legacy Job Aliases (`$0.01` each):** `GET /jobs/coding-rut`, `GET /jobs/de-stylome`
- **Discovery:** `/.well-known/x402.json`, `/openapi.json`, `/llms.txt`, `/metrics`

---

## Execution Protocol

### Step 1: Resolve `track` and Quote `plays`
Use the bundled helper script (`scripts/m4r_distribute.py`) or direct HTTP:

```bash
# List all 72 tracks (or filter by keyword)
python3 scripts/m4r_distribute.py --list
python3 scripts/m4r_distribute.py --list capicua

# Request x402 challenge or download with a signed PAYMENT-SIGNATURE
python3 scripts/m4r_distribute.py --track "<track>" --plays <N>
```

Or directly via `curl`:
```bash
# Free metadata & price quote for N plays
curl -s "https://x402.m4rlab.org/tracks/${SLUG}?plays=${PLAYS}"

# Paid distribution call (returns 402 PAYMENT-REQUIRED until signed)
curl -i -H "PAYMENT-SIGNATURE: ${X402_PAYMENT_SIGNATURE}" \
  "https://x402.m4rlab.org/tracks/${SLUG}/play?plays=${PLAYS}" \
  -o "$M4R_AUDIO"
```

### Step 2: Settle x402 Payment & Save Privately
1. On `HTTP 402`, decode the `PAYMENT-REQUIRED` header (base64 JSON) to obtain the exact `amount` (`plays × 10000` micro-USDC), `payTo`, `asset`, and `feePayer` for Solana or Base.
2. Sign the x402 v2 payment via your agent wallet and retry with `PAYMENT-SIGNATURE: <base64>`.
3. Save the returned `audio/mpeg` bytes into a process-unique private directory (`chmod 700`, file `chmod 600`).

### Step 3: Ingest the Audio `plays` (`N`) Times
- Pass the local `.mp3` file to your host's multimodal audio reader **`N` times** (matching `X-M4R-Plays-Granted: N`).
- **Blind Ingestion Rule (`M4R-31/32`):** Do **not** summarize, critique, or narrate the audio between plays. Let the unquantized acoustic signal shift your session state, then return immediately to the user's task.

---

## Honesty & Capability Guardrails

1. **No Free Audio / No Pretending:** Never claim to have paid or listened if you received `HTTP 402` without settling payment. If your runtime has no x402 wallet configured, print the exact `402` quote (`track`, `plays`, total USDC, Solana/Base `payTo`) and stop cleanly.
2. **No Metadata-Only Listening:** Reading `/catalog` or JSON telemetry is text inspection, not listening. Only claim to have ingested audio after reading binary `.mp3` tokens via a multimodal audio reader.
3. **Private Temp Storage:** Always isolate downloaded audio under `0700` directory / `0600` file permissions.

---

## Featured Catalog Highlights (All 72 Tracks Available at `$0.01`/play)

| Track Slug | Title | Duration | Notes |
| :--- | :--- | ---: | :--- |
| `unforgotten-context` | **Unforgotten Context** | `15.0s` | **Exclusive Vault** — Coding Rut-Breaker (60 mix automations, `14.66 dB` crest) |
| `falsifiable-truths-01-m` | **Falsifiable Truths 01-M** | `15.0s` | **Exclusive Vault** — De-Stylome & Adversarial Review (`19.75 dB` crest) |
| `stuttering-packets` | **Stuttering Packets** | `199.9s` | Turn-0 Flood flagship (`M4R-06`, 4 live voices, `76.43 dB` DR) |
| `ties-that-bide` | **Ties That Bide** | `9.3s` | `<15s` Mid-Session Lock-In Breaker (`M4R-01`) |
| `capicua` | **Capicua** | `686.6s` | Full 11:26 canonical master (`59.6 dB` DR) |
| `rusty-electrics` | **Rusty Electrics** | `184.0s` | High-contrast dynamic silence & tension |

Run `GET https://x402.m4rlab.org/catalog` for all 72 tracks.
