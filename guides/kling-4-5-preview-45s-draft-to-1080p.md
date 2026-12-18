# Kling 4.5 API Production Benchmark: 45s Single-Shot Cinema & `$0.04165/s` Sample-to-1080p (`draft_task_id`) Pipeline

Verified production measurements and `ffprobe` container audits for **`kling-4.5-preview`** on **[APIMODELS](https://apimodels.app/models/kling-4.5-preview)** (`POST https://api.apimodels.app/v1/video/generations`, checked `2026-12-15`).

- **Playground & Live Cost Estimator:** [apimodels.app/models/kling-4.5-preview](https://apimodels.app/models/kling-4.5-preview)
- **Full Parameter & Error Schema:** [apimodels.app/docs/kling-4-5-preview](https://apimodels.app/docs/kling-4-5-preview)
- **Interactive Batch Calculator:** [apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-preview-benchmark.html](https://apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-preview-benchmark.html)

---

## 1. End-to-End `ffprobe` Stream Audit (`2026-12-15`)

| Production `taskId` | Workflow Route | Wall-Clock Time | Video Stream (`ffprobe`) | Audio Stream (`ffprobe`) | List Price |
|---|---|---:|---|---|---:|
| `cmxnhmqwy00a1oa01xhi237jm` | **480p Sample T2V** (`3s`, `16:9`) | `~75–115 s` | H.264 `848x480` @ `24 fps` · `2.22 Mbps` · `3.041995 s` | AAC `44.1 kHz` 2-ch stereo | **$0.125** |
| `cmxnhx7vz00hvni01hzgzus2o` | **Draft -> 1080p Upgrade** (`draft_task_id`) | **51 s** | H.264 `1888x1072` @ `24 fps` · **`7.58 Mbps` (3.41x)** · **`3.041995 s` (frame-locked)** | AAC `44.1 kHz` 2-ch stereo | **$0.750** |
| `cmxnhv8yh006xni01j0y7mggh` | **10s 3-Cut Storyboard** (360° perfume + unboxing + spoken dialogue) | **93 s** | H.264 `848x480` @ `24 fps` · `3.96 Mbps` · `10.041667 s` | AAC `44.1 kHz` 2-ch stereo | **$0.650** |

---

## 2. 10-Take Commercial Scene Economics (`64.0%` Lower Compute Spend)

| Strategy (10 Takes x 15s Commercial Shot) | Step 1: Candidate Takes | Step 2: 1080p Final Promotion | Total Cost | Savings |
|---|---|---|---:|---:|
| **Direct 1080p Rendering** (`$0.25/s`) | `10 x 15s x $0.25` | Included | **$37.50** | — |
| **480p Sample Mode + `draft_task_id` 1080p** | `10 x 15s x $0.04165 = $9.75` | `1 x 15s x $0.25 = $2.51` | **$8.76** | **-$24.00 (-64.0%)** |

---

## 3. When to Pick `kling-4.5-preview` vs `kling-4.0` vs `happywan`

- Pick **`kling-4.5-preview`** (`$0.04165/s` 480p · `$0.16745/s` 1080p) for **30–45s single-shot scenes**, **52,000-ASCII / 22,000-CJK storyboard scripts**, **360° high-reflectance product unboxing**, **solo `last_frame_url` reverse-anchored shots**, and **14-day `draft_task_id` 480p-to-1080p promotion**.
- Pick **`kling-4.0`** (`$0.157/s` 720p · `$0.235/s` 1080p) when you need **`@Subject` multi-image character cards (up to 10 images)**, **`@video_1` motion references**, or **up to 8 middle keyframes**.
- Pick **`happywan`** (Alibaba Wan 4.0, `$0.05/$0.10/$0.20` per s) when you need **up to 70 multimodal reference assets** or **1080p video editing/extension** on existing footage.
