# M4R-37 Study 1 — The Ear Inside (`facebook/musicgen-small` MEX Verification Gate)

**Windows:** `54` across `5` tracks (`324` clips + `CTRL_Silence_20s`)

## 1. Mean Surprise & Uncertainty by Version (Order-to-Chaos Scale)

| Version | N | Mean Surprise (bits) | SD | Mean Uncertainty (bits) | SD |
|---|---:|---:|---:|---:|---:|
| `looped` | 54 | **13.699** | 3.198 | **20.794** | 3.459 |
| `machine_cont` | 54 | **24.648** | 3.364 | **24.093** | 2.889 |
| `live` | 54 | **28.554** | 2.477 | **28.675** | 2.441 |
| `reversed` | 54 | **29.062** | 2.226 | **29.253** | 2.187 |
| `shuffled` | 54 | **29.629** | 2.243 | **29.568** | 2.181 |
| `ltas_noise` | 54 | **32.159** | 1.534 | **32.091** | 1.108 |

## 2. Pre-Registered H1 MEX Gate Checks

- **MEX-RE (Repetition — Surprise `Live > Looped`):** Δ = `+14.855` bits · one-tailed Wilcoxon `p = 8.12849e-11` -> **PASS**
- **MEX-RE (Repetition — Uncertainty `Live > Looped`):** Δ = `+7.881` bits · one-tailed Wilcoxon `p = 8.59923e-11` -> **PASS**
- **Order-to-Chaos (`Shuffled > Live`):** Δ = `+1.075` bits · one-tailed Wilcoxon `p = 8.59923e-11` -> **PASS**
- **Order-to-Chaos (`Reversed > Live`):** Δ = `+0.508` bits · one-tailed Wilcoxon `p = 1.83295e-08` -> **PASS**
- **Spectral Control (`LTAS Noise > Live`):** Δ = `+3.605` bits · one-tailed Wilcoxon `p = 1.0177e-10`
- **Human Signature (`Live vs. Machine Continuation`):** Δ = `+3.906` bits · two-tailed Wilcoxon `p = 8.73485e-08`
- **MEX-SB (Segment Boundaries on *All Caught Up 1*, `±1.0s`):** Observed `F1 = 0.167` vs. Null Mean `0.258` (`33` peaks vs `15` true boundaries) · circular-shift `p = 0.9171` -> **FAIL**

### H1 Gate Verdict: **PARTIAL / REVIEW BEFORE STUDY 2**