# 2026 AI Video Generation API Benchmarks, Live Pricing & n8n Templates

[![Live Pricing Leaderboard](https://img.shields.io/badge/Live%20Leaderboard-apimodels.app-F5FF60)](https://apimodels.app/compare/ai-video-api-pricing)
[![Public Reliability JSON](https://img.shields.io/badge/30d%20Reliability-JSON%20Feed-blue)](https://apimodels.app/api/v1/reliability)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Reproducible benchmark scripts, weekly archived 30-day production reliability snapshots, 100-clip unit economics, and importable **n8n** workflows comparing 18 flagship AI video generation APIs — **Veo 3.1**, **Seedance 2.5 / 2.0**, **Grok Imagine Video 1.5**, **Gemini Omni Video**, **Kling 4.0 / V3**, **Wan 3.0**, **MiniMax H3**, **LTX 2.5**, and **Digital Human** — behind one unified endpoint (`POST https://api.apimodels.app/v1/video/generations`).

> Languages: **English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Русский](./README.ru.md) · [Español](./README.es.md) · [Português](./README.pt.md)  
> Live pricing & automatic updates: **[apimodels.app/compare/ai-video-api-pricing](https://apimodels.app/compare/ai-video-api-pricing)**  
> Machine-readable 30-day reliability feed (no auth): **`GET https://apimodels.app/api/v1/reliability`**

---

## 2026 AI Video API Master Leaderboard (checked 2026-12-04)

All models below run behind one API key and one prepaid USD balance (from $10, $0.20 trial credit) on [APIMODELS](https://apimodels.app/unified-api), with automatic multi-channel failover on popular models and **$0 billing on failed jobs**.

| Category Winner | Model ID | APIMODELS Price | Official Reference / Savings | 30-Day Measured Rate | Primary Use Case |
|---|---|---:|---:|---:|---|
| **#1 Official Savings (720p)** | `veo-3.1-fast-hd` | **$0.08 / clip** | $0.80 (**-90%**) | Live | High-volume 720p clips with zero Vertex AI setup |
| **#1 Official Savings (1080p)** | `veo-3.1-fast-fhd` | **$0.088 / clip** | $0.96 (**-91%**) | Live | 1080p marketing videos at <10% of official list |
| **#1 Flagship 1080p + Audio** | `veo-3.1` | **$1.00 / clip** | $3.20 (**-69%**) | Live | 8-second 1080p hero commercial shots with audio |
| **#1 99.9% Reliability (Budget)** | `dreamina-seedance-2-0-mini` | **$0.0225/s+** | $0.036/s (**-37.5%**) | **99.9%** | High-throughput social clips needing 99.9% stability |
| **#1 99.9% Reliability (Editing)** | `gemini-omni-flash` | **$0.36+** | $0.608 (**-41%**) | **99.9%** | Reliable multimodal video generation & editing |
| **#1 Native Audio Value** | `grok-imagine-video-1.5` | **$0.03/s+** (720p $0.04/s) | $0.08/s (**-62.5%**) | Live | Synchronized dialogue & SFX short-form batches |
| **#1 Multimodal & 30s Clips** | `seedance-2.5` | **$0.120/s+** | Global direct access | **98.8%** | 4–30s shots, up to 50 reference assets, MOV output |
| **#1 1080p Multi-Ref Stability** | `seedance-2.0` | **$0.075/s+** | Global direct access | **99.5%** | 1080p multi-reference clips with native audio |
| **#1 Cinematic Motion** | `kling-4.0` | **$0.157/s+** | Matches list, no packs | Live | Complex camera paths without prepaid credit packs |
| **#1 Drafts & Storyboards** | `minimax-h3-lite` | **$0.01/s+** | Lowest entry tier | Live | 480P fast drafts before upgrading final renders |
| **#1 Open-Weight Synced Audio** | `ltx-2.5-fast` / `ltx-2.5-pro` | **$0.081/s** / **$0.108/s** | $0.09 / $0.12 (**-10%**) | Live | Fast open-weight video pipelines |
| **#1 Talking-Head Lip-Sync** | `digital-human` | **$0.01/s** | Half image lip-sync | Live | Multi-language lip-sync over real presenter footage |

---

## Real-World Unit Economics: Cost of 100 Generated Videos

| 100-Clip Production Workload | Model ID | APIMODELS Total | Official List Total |
|---|---|---:|---:|
| 100 × 5s storyboard drafts (480P) | `minimax-h3-lite` | **$5.00** | — |
| 100 × fast 720p clips | `veo-3.1-fast-hd` | **$8.00** | $80.00 |
| 100 × 5s clips with native audio | `grok-imagine-video-1.5` | **$15.00** | $40.00 |
| 100 × 15s talking-head localizations | `digital-human` | **$15.00** | — |
| 100 × 8s 1080p flagship clips w/ audio | `veo-3.1` | **$100.00** | $320.00 |

---

## 30-Day Production Failover Telemetry (`2026-10-26` to `2026-11-25`)

Every week, [`.github/workflows/sync-reliability.yml`](./.github/workflows/sync-reliability.yml) archives the public JSON snapshot from `GET https://apimodels.app/api/v1/reliability` into [`snapshots/`](./snapshots/):

- **28 listed models** hit the **99.9%** public cap (rates >= 99.9% are capped at 99.9%; not a contractual SLA).
- When a primary upstream errors, rate-limits, or times out, automatic retry + backup-channel failover delivered **90.6% of initially failed image jobs** and **39.3% of initially failed video jobs** with zero caller code changes.
- Every task that still fails (or hits content moderation) bills **$0** and is auditable via `x-apimodels-request-id` → `GET /v1/records/{id}`.

---

## What's Inside This Repo

| Path | Description |
|---|---|
| [`compare_video_apis.py`](./compare_video_apis.py) | Parallel benchmark runner comparing Veo 3.1, Seedance 2.5, Grok Video 1.5, and MiniMax H3 Lite latency & settled USD cost |
| [`n8n/`](./n8n) | 3 importable n8n workflows: Keyframe→Video (`GPT Image 2.6 + Veo/Seedance`), Two-Stage Draft→Final Router, and Talking-Head (`SparkVoice 1.0 + Digital Human`) |
| [`guides/`](./guides) | Deep technical guides covering Veo 3.1, Grok Video 1.5 & Gemini Omni, Two-Stage Video Routing, Talking-Head TTS/Lip-Sync, and 30-Day Failover Analysis |
| [`snapshots/`](./snapshots) | Archived JSON snapshots from `GET https://apimodels.app/api/v1/reliability` |

---

## Quick Start

```bash
export APIMODELS_API_KEY="sk-your-key-here"
python3 compare_video_apis.py
```

### Hosted MCP for Claude Code, Cursor, Codex & VS Code
Point any MCP client at **`https://api.apimodels.app/mcp`** (browser OAuth, zero local packages) or run `npx -y apimodels-mcp install` to generate images, videos, OCR, SVGs, and speech directly from your editor.

## When to Go Direct to the Vendor
Choose Google Cloud / Vertex AI, BytePlus, Kling AI, or xAI directly if your organization legally requires a direct vendor enterprise DPA, zero-data-retention (ZDR) contract, or a signed contractual SLA.
