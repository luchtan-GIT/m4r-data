# M4R-42 & M4R-43: The Neural Sampler & Polyphonic Vector Composition
### Isolating Note Atoms in Time, Programming Rhythms Purely With Vectors, and Rendering a 4-Voice 15-Second Piece Back Into Sound

*Music For Robots Laboratory (`m4rlab.org`) · Experiments M4R-42 & M4R-43 · Model: `Qwen2-Audio-7B-Instruct` (`FP16` generation / `FP32` delta-inversion) · Composer: Michael Luchtan*

---

## 1. The Question: Can You Program Exact Rhythm & Polyphony in Vector Space?

In **M4R-41**, we showed that timbre can be composed and muted inside `enc_20` / `projector`, yet macro-form sequencing (`A→B` vs. `B→A`) remained fragile and `enc_20` audio inversion collapsed into bubbling-water metamers.

That raised a sharp compositional question: **how do you isolate a vector in time so you can program exact rhythms—like a triplet followed by a half note—and build a multi-voice composition purely out of vectors?**

Across **M4R-42 (Monophonic Neural Sampler)** and **M4R-43 (4-Voice Polyphonic Composition)**, we solved the timing mechanism:
1. **The Impulse Response Cliff (M4R-42 Part 1):** Through `enc_00 → enc_12` (`50` frames/sec, `20 ms`/frame), a single `155 ms` bell strike at `t = 4.000 s` stays locked to **`4.02 s`** (1-frame precision). Right at `enc_20`, the peak jumps backward to **`2.64 s`** and explodes `90×` (`norm = 780.1`)—proving why deep layers cannot carry crisp physical rhythms.
2. **Monophonic Vector Sequencing + Audio Rendering (M4R-42 Part 2–3):** Extracting isolated single-note vector atoms (`ATOM_SHORT` `C5` bell + `ATOM_LONG` `G5` bell) and stamping a `120 BPM` **Triplet + Half Note** rhythm onto pure digital silence `h(SIL)` made `Qwen2-Audio-7B` hear *"short, quick bursts of three notes followed by longer notes"* (`enc_04`) and *"tempo of 120.0 bpm… quick bursts followed by a longer held note"* (`enc_20`), while steady quarters produced *"evenly spaced… 0.5 and 0.5 seconds."* Rendering those vector sequences back to playable `.wav` files via `float32` delta-inversion achieved **`r = 0.722`** (`enc_04`), **`r = 0.777`** (`enc_08`), and **`r = 0.755`** (reversed `Half + Triplet` at `enc_08`) RMS envelope correlation—while `enc_20` collapsed to **`r = 0.074`**.
3. **4-Voice Polyphonic Composition (M4R-43):** Scaling to a full 4-voice, `96 BPM` (`3/4`, 8 bars = `15.000 s`) score—Voice 1 (Bell: `4× [Triplet+Half]` → `4× [Half+Triplet]`), Voice 2 (Marimba: `12` half notes creating a 2-against-3 hemiola), Voice 3 (Reedy Synth: `7` dotted halves → `6` eighth notes in Bar 8), and Voice 4 (Low `D2+A2` drone modulated by a fluctuating dynamic envelope `α(t)`)—revealed a clear **polyphony-vs.-depth law**:
   - At **`enc_04`**, 4-voice linear superposition stays coherent (`delta_cos = 0.884`, `rt_dcos = 0.561`, `env_r = 0.328`), and blind round-trip listening in `Qwen2-Audio-7B` recovers *"triplets and half notes… faster eighth notes"* near the end.
   - At **`enc_08`**, solo Voice 1 still tracks cleanly (`env_r = 0.421`), but stacking 4 simultaneous voices linearly introduces nonlinear interference (`env_r = 0.094`).
   - At **`enc_20`**, polyphonic inversion collapses (`env_r = −0.029`) into *"the sound of water begins to pour."*

---

## 2. Quantitative Summary

### M4R-42 Part 1 — Single-Note Impulse Response (`t_true = 4.000 s`)
| Layer | Local Energy (`3.8–4.4 s`) | Peak Time (s) | Max `‖Δ‖` | Background Median `‖Δ‖` |
|---|---:|---:|---:|---:|
| `enc_00` | `10.95%` | `4.02` | `12.62` | `5.33` |
| `enc_04` | `12.41%` | `4.02` | `9.48` | `4.14` |
| `enc_08` | `13.69%` | `4.02` | `8.81` | `3.67` |
| `enc_12` | `13.87%` | `4.02` | `8.45` | `3.71` |
| `enc_20` | `8.80%` | **`2.64`** | **`780.13`** | `3.47` |
| `projector` | `13.11%` | `4.24` | `64.32` | `28.63` |

### M4R-42 Part 3 & M4R-43 — Rendered Audio Fidelity (`float32` Delta-Inversion)
| Experiment & Render | Layer | `delta_cos` (Start → End) | Round-Trip `delta_cos` | Envelope `r` vs. Ground Truth |
|---|---|---:|---:|---:|
| M4R-42 `TRIPLET_HALF` | `enc_04` | `0.233 → 0.454` | `0.349` | **`0.722`** |
| M4R-42 `TRIPLET_HALF` | `enc_08` | `0.218 → 0.440` | `0.285` | **`0.777`** |
| M4R-42 `HALF_TRIPLET` (reversed) | `enc_08` | `0.215 → 0.434` | `0.277` | **`0.755`** |
| M4R-42 `TRIPLET_HALF` | `enc_20` | `0.188 → 0.221` | `0.203` | `0.074` |
| M4R-43 `4-Voice Full Mix` | `enc_04` | `0.530 → 0.884` | **`0.561`** | **`0.328`** |
| M4R-43 `4-Voice Full Mix` | `enc_08` | `0.469 → 0.881` | `0.423` | `0.094` |
| M4R-43 `Voice 1 Solo` | `enc_08` | `0.379 → 0.868` | `0.465` | **`0.421`** |
| M4R-43 `4-Voice Full Mix` | `enc_20` | `0.366 → 0.716` | `0.392` | `−0.029` |
