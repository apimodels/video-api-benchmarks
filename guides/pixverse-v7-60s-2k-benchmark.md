# PixVerse V7 API Benchmark (Dec 2026): 60-Second Single-Pass 2K Video, 0.1s Timeline Cues, Live Gateway Speed & Multi-Model Routing

- **Live 7-Locale Benchmark Matrix:** [apimodels.app/compare/pixverse-v7-vs-kling-4-5-vs-happywan](https://apimodels.app/compare/pixverse-v7-vs-kling-4-5-vs-happywan)
- **60-Second & 0.1s Prompt Blueprint Guide:** [apimodels.app/pixverse-v7-prompt-guide](https://apimodels.app/pixverse-v7-prompt-guide)
- **Developer & ChatGPT/Claude MCP Guide:** [apimodels.app/blog/pixverse-v7-60s-2k-timeline-api-chatgpt-mcp-guide](https://apimodels.app/blog/pixverse-v7-60s-2k-timeline-api-chatgpt-mcp-guide)
- **Last Verified:** `2026-12-16`

---

## 1. Executive Summary

Released on **December 15, 2026**, **PixVerse V7** debuted at **#1 on the Artificial Analysis Text-to-Video (with Audio) Arena (`Elo 1209`)** and **#2 on Image-to-Video (`Elo 1186`, right behind Alibaba's HappyWan)**.

On **APIMODELS** (`POST https://api.apimodels.app/v1/video/generations`), PixVerse V7 (`pixverse-v7`, aliases `pixverse-7` and `pixverse-v7.0`) runs alongside `kling-4.5` and `happywan` on one non-expiring `$10+` prepaid balance (`$0.00` billed on failed tasks, no monthly PixVerse subscription or expiring credit packs):

| Resolution | APIMODELS Rate / Sec | 3s Smoke Test | 15s Commercial | 30s Story Cut | 60s Single Pass |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **480p** | `$0.043/s` | `$0.129` | `$0.645` | `$1.290` | `$2.580` |
| **720p** (default) | `$0.085/s` | `$0.255` | `$1.275` | `$2.550` | `$5.100` |
| **1080p** | `$0.170/s` | `$0.510` | `$2.550` | `$5.100` | `$10.200` |
| **2k** (`2560x1440`) | `$0.320/s` | `$0.960` | `$4.800` | `$9.600` | `$19.200` |

- **Native Synced Audio (`generate_audio: true`):** `$0.00` extra cost across all resolutions.
- **Multi-Image Character & Prop Lock (`image_urls`, `1–9` images):** `$0.00` extra cost using `@image1`..`@image9` prompt tags.

---

## 2. Measured Live Production Smoke-Test Telemetry (`2026-12-16`)

| Mode | Verified Request | Output Stream | Wall-Clock Time | Settled Cost |
| :--- | :--- | :--- | ---: | ---: |
| `text` | `480p · 3s · 16:9 · silent` | `854x480 MP4 · 3.04s` | `40s` | `$0.129` |
| `text` + audio | `720p · 5s · 9:16 · generate_audio: true` | `720x1280 MP4 · 5.04s · AAC` | `81s` | `$0.425` |
| `frame` (`image_url`) | `720p · 5s · 1x opening frame` | `1280x720 MP4 · exact frame-0 match` | `74s` | `$0.425` |
| `reference` (`image_urls`) | `720p · 5s · @image1 + @image2` | `1280x720 MP4 · both subjects locked` | `72s` | `$0.425` |

---

## 3. When to Route to PixVerse V7 vs Kling 4.5 vs HappyWan

| Production Requirement | Recommended Model ID | Why |
| :--- | :--- | :--- |
| **46–60s single-pass video, `[0.1s]` timeline cuts, or Native 2K** | `pixverse-v7` | Only model supporting continuous 3–60s single-pass generation + native 2K + `0.1s` markers (`$1.70` per 10s 1080p w/ audio). |
| **First + last keyframe lock (`last_frame_url`) or 2D Anime Sakuga** | `kling-4.5` | Supports simultaneous `first_frame_url` + `last_frame_url` and 14-day `draft_task_id` 480p-to-1080p promotion (`-64%` on 10-take selections). |
| **Reference video editing (`edit` / `extend`) or 10–70 assets** | `happywan` | #1 I2V Elo; accepts up to `50` images + `10` videos + `10` audios in one request (`$0.05–$0.20/s` GA). |

---

## 4. Zero-Dependency Python Multi-Model Dispatcher

```python
import os, requests

API_KEY = os.environ["APIMODELS_API_KEY"]
URL = "https://api.apimodels.app/v1/video/generations"

def generate_shot(prompt: str, duration: int = 30, resolution: str = "1080p", image_urls: list[str] | None = None, last_frame_url: str | None = None):
    if last_frame_url:
        payload = {"model": "kling-4.5", "prompt": prompt, "duration": min(duration, 45), "resolution": "480p", "last_frame_url": last_frame_url}
    elif image_urls and len(image_urls) > 9:
        payload = {"model": "happywan", "prompt": prompt, "duration": min(duration, 45), "resolution": "1080p", "reference_image_urls": image_urls}
    else:
        payload = {
            "model": "pixverse-v7",
            "prompt": prompt,
            "duration": duration,          # integer 3..60
            "resolution": resolution,      # 480p | 720p | 1080p | 2k
            "aspect_ratio": "16:9",
            "generate_audio": True,        # $0.00 surcharge
            **({"image_urls": image_urls} if image_urls else {}),
        }
    r = requests.post(URL, headers={"Authorization": f"Bearer {API_KEY}"}, json=payload, timeout=30)
    r.raise_for_status()
    return r.json()
```
