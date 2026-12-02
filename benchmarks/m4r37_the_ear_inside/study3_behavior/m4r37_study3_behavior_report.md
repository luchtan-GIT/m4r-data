# M4R-37 Study 3 — What Listening Does (`Qwen2-Audio-7B-Instruct`, DAT Behavior)

**Trials:** `1990` (`54` windows × `6` versions × `5` seeds + `270` paired silence + `100` text-only) · **Primary Scorer:** `dat_minilm` (valid rate: `83.0%`)

## 1. Order-to-Chaos & Control Comparison (Mean DAT Score, 0–100 scale)

| Version | N Valid | Mean DAT (`glove`) | Mean DAT (`minilm`) | Δ vs. Silence (paired `p`) | Δ vs. Live (paired `p`) |
|---|---:|---:|---:|---|---|
| `looped` | 211 | **nan** | 72.041 | `+0.845` (`p=1.281e-01`) | `+2.996` (`p=1.093e-02`) |
| `machine_cont` | 230 | **nan** | 67.433 | `-3.610` (`p=1.319e-01`) | `-1.344` (`p=9.732e-01`) |
| `live` | 216 | **nan** | 68.418 | `-2.338` (`p=2.899e-01`) | reference |
| `reversed` | 236 | **nan** | 70.400 | `+0.266` (`p=2.743e-01`) | `+1.177` (`p=1.331e-01`) |
| `shuffled` | 202 | **nan** | 71.505 | `+1.195` (`p=3.773e-01`) | `+4.002` (`p=1.189e-02`) |
| `ltas_noise` | 216 | **nan** | 71.149 | `+0.775` (`p=1.564e-01`) | `+2.511` (`p=2.021e-02`) |
| `silence` | 245 | **nan** | 70.634 | baseline | — |
| `text_only` | 95 | **nan** | 66.266 | `-4.367` (MWU `p=1.021e-04`) | — |

## 2. H3 — The Robot Cheung Test (`ΔDAT = Live − Silence` vs. `Surprise × Uncertainty`)

- **β₁ (Surprise `S_z`):** `+2.2056` (`p = 0.5837`)
- **β₂ (Uncertainty `U_z`):** `+2.1410` (`p = 0.5895`)
- **β₃ (`Surprise × Uncertainty`):** **`+4.4234`** (95% CI: `[+2.4958, +6.3510]`, `p = 0.0000`)
- **H3 Verdict:** **REVERSED (`β₃ > 0`, 95% CI excludes 0)**

## 3. Study 2 → Study 3 Mediation (Do Insides Predict Behavior?)

- **`layer_08_r_lag0_z`:** `β = +0.4323` (`p = 0.7512`)
- **`layer_32_disp_vs_silence_z`:** `β = -0.3082` (`p = 0.8316`)
- **`next_token_entropy_bits_z`:** `β = -0.0279` (`p = 0.9863`)

### Pooled Across All 6 Audio Versions (`N ≈ 1,620`)

- Pearson `r(mean_surprise, DAT)` = **`-0.0305`** (`p = 2.704e-01`, `N=1311`)
- Pearson `r(mean_uncertainty, DAT)` = **`+0.0005`** (`p = 9.862e-01`, `N=1311`)
- Pearson `r(layer_32_disp_vs_silence, DAT)` = **`+0.0770`** (`p = 5.294e-03`, `N=1311`)
- Pearson `r(next_token_entropy_bits, DAT)` = **`+0.0349`** (`p = 2.071e-01`, `N=1311`)
