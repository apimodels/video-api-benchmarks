# 2026 AI Video Generation API Benchmarks, Live Pricing & n8n Templates

[![APIMODELS 30d Reliability](https://apimodels.app/api/v1/badge/overall.svg)](https://apimodels.app/reliability) [![Kling 4.5 Rate & Status](https://apimodels.app/api/v1/badge/kling-4.5.svg)](https://apimodels.app/models/kling-4.5) [![Seedance 2.0 Mini](https://apimodels.app/api/v1/badge/seedance-2.0-mini.svg)](https://apimodels.app/access/seedance-2-0-mini-fast-api) [![Nano Banana 3](https://apimodels.app/api/v1/badge/nano-banana-3.svg)](https://apimodels.app/models/nano-banana-3) [![GPT-6 Luna](https://apimodels.app/api/v1/badge/gpt-6-luna.svg)](https://apimodels.app/models/gpt-6-luna)

[![Live Pricing Leaderboard](https://img.shields.io/badge/Live%20Leaderboard-apimodels.app-F5FF60)](https://apimodels.app/compare/ai-video-api-pricing)
[![Public Reliability JSON](https://img.shields.io/badge/30d%20Reliability-JSON%20Feed-blue)](https://apimodels.app/api/v1/reliability)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)

Reproducible benchmark scripts, weekly archived 30-day production reliability snapshots, 100-clip unit economics, and importable **n8n** workflows comparing 18 flagship AI video generation APIs — **Veo 3.1**, **Seedance 2.5 / 2.0**, **Grok Imagine Video 1.5**, **Gemini Omni Video**, **Kling 4.0 / V3**, **Wan 3.0**, **MiniMax H3**, **LTX 2.5**, and **Digital Human** — behind one unified endpoint (`POST https://api.apimodels.app/v1/video/generations`).

> Languages: **English** · [中文](./README.zh-CN.md) · [日本語](./README.ja.md) · [한국어](./README.ko.md) · [Русский](./README.ru.md) · [Español](./README.es.md) · [Português](./README.pt.md)  
> Live pricing & automatic updates: **[apimodels.app/compare/ai-video-api-pricing](https://apimodels.app/compare/ai-video-api-pricing)**  
> Machine-readable 30-day reliability feed (no auth): **`GET https://apimodels.app/api/v1/reliability`**

---

## 2026 AI Video API Master Leaderboard (checked 2026-12-26 — Full Seedance 2.6 & Two-Stage Series GA)

> **Seedance 2.6 & 2.6 Flash Live in Production (Dec 2026):** Both **`seedance-2.6`** (720p / 1080p / **native 4K**, 4–30s, up to 50 multimodal refs) and **`seedance-2.6-flash`** (`~$0.102/s` 720p · `~$0.207/s` 1080p — **50.6%–60.0% below EvoLink**, unavailable on Kie.ai) are live on `POST /v1/video/generations`. Pair them with **Official Direct Seedance 2.0 Mini (`$0.028/s`, 20% below official)** or **Fast (`$0.050/s`, 10% below official)** in a two-stage draft-to-final pipeline to cut 10-draft 1080p production spend by **85%** (`$31.50 → $4.55`). See **[Two-Stage Seedance Pipeline Guide](./guides/seedance-series-two-stage-pipeline.md)**, **[Live 10-Tier Pricing vs EvoLink & Kie.ai](https://apimodels.app/compare/seedance-2-6-api-pricing)**, and **[Full Seedance Series Pricing](https://apimodels.app/access/seedance-api-pricing)**.

All models below run on one prepaid USD balance (from $10, $0.20 trial credit) across browser Playgrounds, [Creator MCP Studio (`apimodels.app/mcp`)](https://apimodels.app/mcp), zero-VRAM ComfyUI nodes, and one unified API key on [APIMODELS](https://apimodels.app), with automatic multi-channel failover on popular models and **$0 billing on failed jobs**.

| Category Winner | Model ID | APIMODELS Price | Official Reference / Savings | 30-Day Measured Rate | Primary Use Case |
|---|---|---:|---:|---:|---|
| **#1 Native 4K & 50-Ref Director Master** | `seedance-2.6` | **~$0.254/s** (720p) · **~$0.630/s** (1080p) · **~$1.023/s** (4K) | **-18.1% to -19.4%** vs EvoLink (`404` on Kie.ai) | Live (GA) | ByteDance Seedance 2.6: 4–30s (`-1`), native 4K, 50 refs (30 img+10 vid+10 aud), edit/extend · [10-Tier Pricing](https://apimodels.app/compare/seedance-2-6-api-pricing) · [40 Prompts](https://apimodels.app/seedance-2-6-prompts) · [7-Locale Docs](https://apimodels.app/docs/seedance-2-6) |
| **#1 High-Speed 1080p Multi-Shot Value** | `seedance-2.6-flash` | **~$0.102/s** (720p) · **~$0.207/s** (1080p) | **-50.6% to -60.9%** vs EvoLink (`404` on Kie.ai) | Live (GA) | ByteDance Seedance 2.6 Flash: 4–30s, 20 multimodal refs, `0.6s` rhythm cuts & video edit/extend (`$0.061/$0.123/s` w/ ref video) · [Full Series Pricing](https://apimodels.app/access/seedance-api-pricing) |
| **#1 Official Direct Real-Person Batch & Drafts** | `seedance-2.0-mini` / `seedance-2.0-fast` | Mini **$0.028/s** (480p) · Fast **$0.050/s** (480p) | **20% & 11% below official · 56–61% below fal.ai** | Live (`136s` / `150s` P50) | 9-image + video + audio batch clips w/ real-person URLs & persistent `asset://` portraits (`$14–$25` / 100 clips) · [Batch API Hub](https://apimodels.app/access/seedance-2-0-mini-fast-api) · [Two-Stage `-85%` Guide](https://apimodels.app/compare/seedance-2-0-mini-fast-vs-seedance-2-6) · [7-Locale Docs](https://apimodels.app/docs/seedance-2-0-official) |
| **#1 60s Single-Pass 2K & T2V Elo Leader** | `pixverse-v7` (`pixverse-7`) | **$0.043/s** (480p) · **$0.085/s** (720p) · **$0.17/s** (1080p) · **$0.32/s** (2K) | No monthly sub · **$0 audio & 1–9 ref surcharge** | Live (40–81s Dec 16–17 smoke tests) | PixVerse V7 (#1 Artificial Analysis T2V w/ Audio `Elo 1209`): 3–60s single-pass, `0.1s` `[0.xs]` timeline cuts, 1–9 `@image` refs · [60s 2K Pricing](https://apimodels.app/access/pixverse-v7-api-pricing) · [60s 3-Way Benchmark](https://apimodels.app/compare/pixverse-v7-vs-kling-4-5-vs-happywan) · [7-Locale API Docs](https://apimodels.app/docs/pixverse-v7) |
| **#1 45s Sample-to-1080p Cinema & AI Anime** | `kling-4.5` | **$0.065/s** (480p) · **$0.25/s** (1080p) | **-65% multi-take** via 14-day `draft_task_id` | Live (`70–89s` Dec 17 benchmark) | Kuaishou Kling 4.5: 3–45s or `auto`, 2D/3D AI anime physics, 52k-char scripts · [Free Trial Guide](https://apimodels.app/access/kling-4-5-free) · [Pricing](https://apimodels.app/access/kling-4-5-api-pricing) · [ComfyUI Suite](https://github.com/apimodels/ComfyUI-APIMODELS) · [7-Locale Docs](https://apimodels.app/docs/kling-4-5) |
| **#1 Relaxed-Moderation 30s Synced Audio** | `wan-3.0-spicy` | **$0.06/s** (480p) · **$0.12/s** (720p) · **$0.24/s** (1080p) | **$0 on refused calls** · 20 multimodal refs | Live | Relaxed-moderation route for combat, horror VFX, swimwear & mature drama · [Spicy API Matrix](https://apimodels.app/access/relaxed-moderation-video-api) · [7-Locale Docs](https://apimodels.app/docs/wan-3-0-spicy) |
| **#1 45s Single-Pass & 70-Ref Cinema** | `happywan` / `happywan-prime` | **$0.05/s+** (480p $0.05 · 720p $0.10 · 1080p $0.20) | **-62% to -70%** vs Seedance 2.5 | Live (GA) | Alibaba Wan 4.0: 2–45s native audio, 70 refs (50 img+10 vid+10 aud) & 1080P video edit/extend |
| **#1 720p 4-Ref Character Dialogue Value** | `muse-video` | **$0.037/s** (4→5s = $0.0296/s) | Self-serve API / MCP (no Meta account) | **94.5%** (2,768 calls) | Meta Muse Video: 720p 4–20s (16:9/9:16), native English dialogue/music + 1–4 character refs ($0 surcharge) · [205 prompts](https://github.com/apimodels/muse-video-prompts) |
| **#1 Zero-Vertex Synced 8s Clips** | `veo-3.1-lite` | **$0.08–$0.16 / clip** | Zero Vertex AI setup | Live | 8-second 720p / 1080p clips with native synced audio |
| **#1 High-Speed Synced Audio** | `grok-imagine-video-1.5-lite` | **$0.01/s+** (720p $0.015/s) | $0.02/s (**-50% to -64%**) | Live | ~12s turnaround 1–15s drafts & single start-frame clips |
| **#1 Multi-Image Audio Value** | `grok-imagine-video-1.5` | **$0.03/s+** (720p $0.04/s) | $0.08/s (**-62% to -71%**) | Live | Up to 7 reference images ($0 img fee) + synced dialogue/SFX |
| **#1 99.9% Reliability (9-Ref Multimodal Value)** | `dreamina-seedance-2-0-mini` | **$0.0225/s+** (`5s = $0.1125`) | `≈$0.0352/s` (**-36% vs official · -69% vs fal.ai**) | **99.9%** | Zero-topup `$0.20` trial runs & `$11.25` 100-clip anime/product batches · [Batch API Hub](https://apimodels.app/access/seedance-2-0-mini-fast-api) |
| **#1 99.9% Reliability (Editing)** | `gemini-omni-flash` | **$0.36+** | $0.608 (**-41%**) | **99.9%** | Reliable multimodal video generation & editing |
| **#1 30s Flat-Rate Narrative** | `seedance-2.5-lite` | **$2.50 / clip** (15s/30s 720p) | **-69%** vs 30s std ($8.10) | Live | 30s 720p takes with up to 9 reference images ($0.083/s) |
| **#1 Multimodal 50-Asset & 1080p** | `seedance-2.5` | **$0.120/s+** (1080p $0.669/s) | Global no-KYB access | **98.8%** | 4–30s shots, 50 reference assets, video edit/extend, MOV |
| **#1 1080p Multi-Ref Stability** | `seedance-2.0` | **$0.075/s+** | Global direct access | **99.5%** | 1080p multi-reference clips with native audio |
| **#1 Keyframe & `@subject` Control** | `kling-4.0` / `kling-4.0-flash` | **$0.157/s+** / **$0.094/s** | Matches list, no packs | Live | Start-middle-end keyframes & named `@subject`/`@voice` |
| **#1 Multimodal Value (9 Refs + Audio)** | `minimax-h3-lite` | **$0.01/s** (480P) · **$0.02/s** (768P) | $0.025 / $0.04 (**-50% to -60%**) | Live (6,290+ clips/30d) | 1–15s synced audio, 9 free ref images + 3 free audio (lip-sync/music), 9:16 social & animation |
| **#1 Open-Weight Synced Audio** | `ltx-2.5-fast` / `ltx-2.5-pro` | **$0.081/s** / **$0.108/s** | $0.09 / $0.12 (**-10%**) | Live | Fast open-weight video pipelines |
| **#1 Talking-Head Lip-Sync** | `digital-human` | **$0.01/s** | Half image lip-sync | Live | Multi-language lip-sync over real presenter footage |

---

## Real-World Unit Economics: Cost of 100 Generated Videos

| 100-Clip Production Workload | Model ID | APIMODELS Total | Official List Total |
|---|---|---:|---:|
| 100 × 4s synced-audio social drafts (480p) | `grok-imagine-video-1.5-lite` | **$4.00** | $8.00 |
| 100 × 5s multimodal synced-audio clips (480P) | `minimax-h3-lite` | **$5.00** | $12.50 |
| 100 × 5s 9-ref + video + audio clips (480p, non-human) | `dreamina-seedance-2-0-mini` | **$11.25** | ~$17.60 (`~$36.05` on fal.ai) |
| 100 × 5s 9-ref + real-person `asset://` clips (480p) | `seedance-2.0-mini` | **$14.00** | ~$17.60 (`~$36.05` on fal.ai) |
| 100 × 5s high-coherence batch clips (480p, Official Direct) | `seedance-2.0-fast` | **$25.00** | $28.00 (`~$56.25` on fal.ai) |
| 100 × 10s 768P character-lock / lip-sync clips | `minimax-h3-lite` | **$20.00** | $40.00 |
| 100 × fast 720p clips | `veo-3.1-fast-hd` | **$8.00** | $80.00 |
| 100 × 5s clips with native audio (480p / 720p) | `grok-imagine-video-1.5` | **$15.00 / $20.00** | $40.00 / $70.00 |
| 100 × 10s 720p 4-ref character-locked talking clips | `muse-video` | **$37.00** | — (no public Meta API) |
| 100 × 5s keyframe-controlled 720p clips | `kling-4.0-flash` | **$47.00** | $47.00 (no monthly sub) |
| 100 × 8s 1080p flagship clips w/ audio | `veo-3.1` | **$100.00** | $320.00 |
| 100 × 30s 720p narrative scenes (<=9 refs) | `seedance-2.5-lite` | **$250.00** | $810.00 (vs std 2.5) |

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
| [`compare_video_apis.py`](./compare_video_apis.py) | Parallel benchmark runner comparing Seedance 2.5, Kling 4.0 Flash, Grok Video 1.5 / 1.5 Lite, Veo 3.1, and MiniMax H3 Lite latency & settled USD cost |
| [`guides/seedance-2-0-mini-fast-sub-005-batch-benchmark.md`](./guides/seedance-2-0-mini-fast-sub-005-batch-benchmark.md) | Dec 2026 Sub-`$0.05/s` Multimodal Video Benchmark: `dreamina-seedance-2-0-mini` (`$0.0225/s`, `-69%` vs fal), `seedance-2.0-mini` (`$0.028/s`), & `seedance-2.0-fast` (`$0.050/s`) vs 4 budget siblings, 100-clip ledger & `reference_video_urls` billing rules |
| [`guides/seedance-series-two-stage-pipeline.md`](./guides/seedance-series-two-stage-pipeline.md) | Dec 2026 Full Seedance Series Architecture: 8-tier pricing matrix (`2.0 Mini $0.0225/$0.028/s` → `2.6 Flash $0.102/s` → `2.6 Native 4K`), token settlement math, `asset://` portrait reuse & runnable Python two-stage router |
| [`guides/pixverse-v7-60s-2k-benchmark.md`](./guides/pixverse-v7-60s-2k-benchmark.md) | Dec 2026 PixVerse V7 (`pixverse-v7`, #1 T2V Elo 1209) benchmark: 3–60s single-pass 2K pricing, Dec 16 live smoke-test latency, `0.1s` timeline prompting & multi-model Python router |
| [`guides/seedance-2-5-vs-kling-4-0-vs-grok-video-1-5.md`](./guides/seedance-2-5-vs-kling-4-0-vs-grok-video-1-5.md) | 2026 7-tier deep dive across Seedance 2.5 ($2.50 30s Lite, 50 refs, 1080p), Kling 4.0 (start-middle-end keyframes), and Grok Video 1.5 ($0.01/s Lite) |
| [`n8n/`](./n8n) | 3 importable n8n workflows: Keyframe→Video (`GPT Image 2.6 + Veo/Seedance`), Two-Stage Draft→Final Router, and Talking-Head (`SparkVoice 1.0 + Digital Human`) |
| [`guides/`](./guides) | Deep technical guides covering Veo 3.1, Grok Video 1.5 & Gemini Omni, Seedance 2.5 vs Kling 4.0 vs Grok 1.5, and Talking-Head TTS/Lip-Sync |
| [`snapshots/`](./snapshots) | Archived JSON snapshots from `GET https://apimodels.app/api/v1/reliability` |

---

## Quick Start

```bash
export APIMODELS_API_KEY="sk-your-key-here"
python3 compare_video_apis.py
```

### Hosted MCP for Claude Code, Cursor, Codex & VS Code
Point any MCP client at **`https://api.apimodels.app/mcp`** (browser OAuth, zero local packages) or run `npx -y apimodels-mcp install` to generate images, videos, OCR, SVGs, and speech directly from your editor.

### Open-Source 2D Anime & Western Comic Character Studio: CharaCraft (`4,479` MIT Assets + `/mcp`)
- **[CharaCraft (`stimQQ/characraft`)](https://github.com/stimQQ/characraft)** · **[Live Web Studio](https://characraft.wqtfdmscd.workers.dev)** · **[Remote Streamable HTTP `/mcp`](https://characraft.wqtfdmscd.workers.dev/mcp)** · **[Python 3 MCP → Seedream 5.5 + HappyWan Gist](https://gist.github.com/stimQQ/ca03aa9c197128b1cbc0c0bb49aaaf0a)** — browse or query **4,479** MIT-licensed 2D anime & Western comic turnaround sheets, 15-colorway outfits, multi-color portraits, and 3D pose mannequins/depth maps, then synthesize consistent character keyframes with `doubao-seedream-5-5` and animate 2–45s native-audio clips with `happywan` via `POST https://api.apimodels.app/v1/video/generations`.

## When to Go Direct to the Vendor
Choose Google Cloud / Vertex AI, BytePlus, Kling AI, or xAI directly if your organization legally requires a direct vendor enterprise DPA, zero-data-retention (ZDR) contract, or a signed contractual SLA.

---

## Kling 25-Model Suite & 7 Open-Source Batch Video Pipelines (New — Dec 2026)

Use **Kling 4.0** (`$0.157/s` 720p · `$0.235/s` 1080p), **Kling 4.0 Flash** (`$0.094/s`), **Motion Control** (`$0.06–$0.15/s`), **Lip Sync** (`$0.067/5s`, `$0` face detection), and **5-Minute Talking Avatars** (`$0.054/s` Std · `$0.11/s` Pro) without monthly 31-day credit expiry or `$500` enterprise packs:

- **Interactive Credit-Expiry vs Pay-As-You-Go Calculator:** [apimodels.github.io/kling-4-0-studio-benchmarks](https://apimodels.github.io/kling-4-0-studio-benchmarks/) · [Pricing Hub](https://apimodels.app/access/kling-api-pricing) · [No-Subscription Guide](https://apimodels.app/blog/use-kling-without-subscription-pay-as-you-go)
- **Zero-Code Playgrounds:** [Kling 4.0](https://apimodels.app/models/kling-4.0) · [Motion Control](https://apimodels.app/models/kling-motion-control) · [Lip Sync](https://apimodels.app/models/kling-lip-sync) · [5-Min Avatar](https://apimodels.app/models/kling-avatar)
- **Open-Source Batch Integrations:** [Open WebUI Pipe](https://github.com/apimodels/openwebui-kling-video) ([guide](https://apimodels.app/blog/open-webui-kling-4-0-video-generation-setup)) · [MoneyPrinterTurbo AI B-Roll](https://github.com/apimodels/moneyprinterturbo-kling) ([PR #1902](https://github.com/harry0703/MoneyPrinterTurbo/pull/1902), [guide](https://apimodels.app/blog/moneyprinterturbo-kling-ai-faceless-shorts-pipeline)) · [Toonflow 60-Ep Short Drama](https://github.com/apimodels/toonflow-kling-provider) ([guide](https://apimodels.app/blog/ai-short-drama-kling-4-0-toonflow-storyboard-guide)) · [Vercel AI SDK + Remotion](https://github.com/apimodels/remotion-kling-starter) ([guide](https://apimodels.app/blog/vercel-ai-sdk-remotion-kling-4-0-video-pipeline)) · [Activepieces & Dify Shopify](https://github.com/apimodels/activepieces-piece-kling) ([guide](https://apimodels.app/blog/automate-shopify-product-videos-kling-activepieces-dify)) · [SillyTavern Talking Avatar](https://github.com/apimodels/SillyTavern-Kling-Avatar) ([guide](https://apimodels.app/blog/sillytavern-talking-video-avatar-kling-extension-guide))
