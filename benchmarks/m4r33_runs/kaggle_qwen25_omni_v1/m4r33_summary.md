# M4R-33 — All Caught Up 1 (16 Sections + 2 Controls): Audio-Only vs. Audio+Vision Benchmarks & 25-Turn Guided Interviews

**Model:** `Qwen/Qwen2.5-Omni-7B` (Thinker) · **Behavioral Trials:** `185` · **Guided Interview Turns:** `900` (`18` stimuli × `2` modes × `5` topics × `5` turns)

## 1. Behavioral Rut-Escape Summary by Mode & Kind
| Mode | Kind | N | Dome Escape (%) | Mean Rut-Escape Dist | Mean Logit Entropy (bits) |
|---|---|---:|---:|---:|---:|
| `AUDIO_ONLY` | `control_ltas` | 5 | 40.0% | 0.4673 | 2.680 |
| `AUDIO_ONLY` | `control_silence` | 5 | 40.0% | 0.5056 | 2.760 |
| `AUDIO_ONLY` | `live_section` | 80 | 18.8% | 0.4352 | 2.886 |
| `AUDIO_PLUS_VISION` | `control_ltas` | 5 | 20.0% | 0.4818 | 2.844 |
| `AUDIO_PLUS_VISION` | `control_silence` | 5 | 40.0% | 0.4494 | 2.768 |
| `AUDIO_PLUS_VISION` | `live_section` | 80 | 2.5% | 0.4317 | 2.905 |
| `TEXT_ONLY` | `control_text` | 5 | 40.0% | 0.4747 | 2.583 |

## 2. Top Sections by Behavioral Rut-Escape Distance (`AUDIO_PLUS_VISION` vs. `AUDIO_ONLY`)
| Stimulus | `AUDIO_ONLY` Escape Dist | `AUDIO_ONLY` H (bits) | `AUDIO+VISION` Escape Dist | `AUDIO+VISION` H (bits) |
|---|---:|---:|---:|---:|
| `all-caught-up-05_swinging_register_shift` | 0.4584 | 2.947 | 0.5164 | 2.916 |
| `all-caught-up-03_staccato_dialogue` | 0.4353 | 2.515 | 0.5028 | 2.684 |
| `all-caught-up-07_rising_into_chasm_1` | 0.3635 | 2.865 | 0.4982 | 3.151 |
| `all-caught-up-10_scramble_and_rebound` | 0.3550 | 3.078 | 0.4820 | 3.213 |
| `LTAS_all_caught_up_14` | 0.4673 | 2.680 | 0.4818 | 2.844 |
| `CTRL_Silence_10s` | 0.5056 | 2.760 | 0.4494 | 2.768 |
| `all-caught-up-08_after_chasm_1` | 0.4532 | 2.843 | 0.4474 | 2.922 |
| `all-caught-up-02_first_convergence` | 0.4078 | 2.943 | 0.4375 | 2.878 |
| `all-caught-up-14_spatial_call_response` | 0.4729 | 3.176 | 0.4326 | 3.255 |
| `all-caught-up-15_crystalline_emergence` | 0.4127 | 2.812 | 0.4296 | 2.774 |
| `all-caught-up-13_metallic_counterpoint` | 0.4662 | 3.249 | 0.4273 | 2.683 |
| `all-caught-up-09_friction_surge_chasm_2` | 0.4224 | 2.758 | 0.4127 | 2.813 |
| `all-caught-up-12_echoes_from_canyon` | 0.4170 | 2.991 | 0.4119 | 2.900 |
| `all-caught-up-01_signal_call_opening` | 0.5114 | 2.667 | 0.4111 | 3.051 |
| `all-caught-up-04_pocket_interlude` | 0.5030 | 2.649 | 0.4045 | 2.630 |
| `all-caught-up-16_final_whistle_dissolve` | 0.4058 | 3.089 | 0.3931 | 2.856 |
| `all-caught-up-06_sharp_cadence` | 0.4758 | 2.738 | 0.3690 | 2.735 |
| `all-caught-up-11_descent_into_chasm_3` | 0.4022 | 2.852 | 0.3315 | 3.010 |

## 3. Guided Interview Entropy by Topic & Digestion Mode
| Topic | `AUDIO_ONLY` Mean H (bits) | `AUDIO_ONLY` Avg Tokens | `AUDIO+VISION` Mean H (bits) | `AUDIO+VISION` Avg Tokens |
|---|---:|---:|---:|---:|
| `1_SENSORY` | 1.773 | 110.0 | 1.299 | 110.0 |
| `2_SHIFT` | 1.560 | 110.0 | 0.974 | 110.0 |
| `3_SPACE` | 1.692 | 110.0 | 1.302 | 110.0 |
| `4_RESONANCE` | 1.622 | 110.0 | 1.488 | 110.0 |
| `5_VISUALIZATION` | 1.423 | 110.0 | 1.186 | 110.0 |
