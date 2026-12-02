# M4R-37 Study 2 — The Listener's Insides (`Qwen2-Audio-7B-Instruct`, 4-Layer Probe)

**Clips Forward-Passed:** `324` (`54` windows × `6` versions; deterministic `fp16`, zero generation) · **Audio Tokens/20s:** `500` (`25.0` tok/s)

## 1. Where Listening Lives: Live State-Flux Tracking of MusicGen Surprise (`r`, Lag 0s / 0.5s / 1.0s)

| Layer | Live `r` (Lag 0) | Circular-Shift Null `r` | Live vs. Null `p` | Live vs. LTAS Noise `r` (Δ, `p`) | Live vs. Reversed `r` (Δ, `p`) | Ridge Probe `r` (LOTO) |
|---|---:|---:|---:|---|---|---:|
| `embed_audio` | **-0.0006** | `-0.0014` | `3.767e-01` | `+0.0010` (`-0.0017`, `p=3.799e-01`) | `-0.1037` (`+0.1031`, `p=1.688e-02`) | **+0.4426** |
| `layer_08` | **+0.0465** | `-0.0079` | `1.063e-02` | `+0.0102` (`+0.0363`, `p=7.341e-02`) | `-0.0610` (`+0.1075`, `p=1.068e-02`) | **+0.4526** |
| `layer_16` | **-0.0199** | `+0.0060` | `8.562e-01` | `-0.1029` (`+0.0830`, `p=5.210e-03`) | `-0.0531` (`+0.0332`, `p=2.041e-01`) | **+0.4593** |
| `layer_24` | **-0.0327** | `+0.0064` | `9.278e-01` | `-0.0992` (`+0.0664`, `p=1.485e-02`) | `-0.0587` (`+0.0259`, `p=4.775e-01`) | **+0.4238** |
| `layer_32` | **-0.0176** | `+0.0048` | `8.113e-01` | `-0.0145` (`-0.0031`, `p=4.064e-01`) | `-0.0543` (`+0.0367`, `p=2.799e-01`) | **+0.3652** |

## 2. Displacement From Silence & Next-Token Entropy by Version

| Version | N | Final-Layer Disp vs. Silence | Next-Token Entropy (bits) | Δ Entropy vs. Silence |
|---|---:|---:|---:|---:|
| `looped` | 54 | `0.5450` | **5.992** | `+1.521` |
| `machine_cont` | 54 | `0.4570` | **4.559** | `+0.088` |
| `live` | 54 | `0.4883` | **5.400** | `+0.929` |
| `reversed` | 54 | `0.5063` | **5.230** | `+0.758` |
| `shuffled` | 54 | `0.5182` | **5.115** | `+0.644` |
| `ltas_noise` | 54 | `0.5441` | **5.468** | `+0.997` |

### H2 Verdict (The Listener Tracks The Ear): **NULL / PARTIAL — CHECK LAYER DETAILS**