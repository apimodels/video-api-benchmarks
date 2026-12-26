# ByteDance Seedance Series (2.0 Mini/Fast → 2.5 → 2.6 & 2.6 Flash): Two-Stage Production Architecture & Token Billing Audit

> **Canonical Interactive References (Checked 2026-12-26):**
> - **Full Seedance Series API Pricing (`2.6`, `2.6 Flash`, `2.5`, `2.0 Fast/Mini`):** https://apimodels.app/access/seedance-api-pricing
> - **Two-Stage Draft-to-Final Cost Guide (`-85%` on 10-Draft Shots):** https://apimodels.app/compare/seedance-2-0-mini-fast-vs-seedance-2-6
> - **Seedance 2.6 & 2.6 Flash 10-Tier Pricing vs EvoLink & Kie.ai:** https://apimodels.app/compare/seedance-2-6-api-pricing
> - **Seedance 2.6 & 2.6 Flash 40-Case Multi-Shot Prompt Dataset:** https://apimodels.app/seedance-2-6-prompts ([Open JSONL Repo](https://github.com/apimodels/seedance-2-6-prompts))
> - **7-Locale REST API Specs:** [Seedance 2.6 / Flash](https://apimodels.app/docs/seedance-2-6) · [Seedance 2.0 / Fast / Mini (`asset://`)](https://apimodels.app/docs/seedance-2-0-official) · [Seedance 2.5](https://apimodels.app/docs/seedance-2-5)

---

## 1. Executive Verdict: Stop Burning Flagship Budget on Prompt Exploration

In production AI video pipelines (short dramas, e-commerce SKU reels, multi-shot brand spots), **70%–90% of API calls are spent iterating camera motion, blocking, and cut timing** rather than rendering final master deliverables.

- **Brute-force 1-stage anti-pattern:** Running 10 five-second `1080p` iterations directly on `seedance-2.6` (`~$0.630/s`, `$3.15` per 5s clip) burns **`~$31.50` per approved shot** (`~$3,150` for a 100-shot episode).
- **Two-stage Seedance Series pipeline:**
  1. **Stage 1 (Camera & Prompt Lock):** Run 10 five-second `480p` drafts on **`seedance-2.0-mini`** (`$0.028/s` = `$0.14/clip`, 20% below BytePlus official list, real-person photos & `asset://` supported) or **`dreamina-seedance-2-0-mini`** (`$0.0225/s` = `$0.1125/clip`, 44% below BytePlus Mini — runnable immediately inside the `$0.20` free sign-up credit). Total for 10 drafts = **`$1.13–$1.40`**.
  2. **Stage 2 (Final Master Render):** Change **1 field** (`model`) on the exact same `POST https://api.apimodels.app/v1/video/generations` endpoint to **`seedance-2.6-flash`** (`1080p ~$0.207/s` = `$1.04` per 5s, **60.0% below EvoLink**) or **`seedance-2.6`** (`1080p ~$0.630/s` = `$3.15`, or **native 4K** `~$1.023/s` = `$5.12`).
  - **Net Cost per Approved 1080p Shot (10 drafts + 1 master):** **`$2.44`** (with `2.6-flash` master) or **`$4.55`** (with `2.6` master) — an **85.6% to 92.3% cost reduction** with zero schema changes.

---

## 2. Complete 8-Model Seedance Series Matrix on APIMODELS (Checked 2026-12-26)

All tiers share `POST https://api.apimodels.app/v1/video/generations` and settle `$0.00` on failed or moderation-blocked tasks:

| Model ID | Resolutions | Duration | Est. Rate (No Ref Video) | Real-Person / Refs | Best Production Role |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `dreamina-seedance-2-0-mini` | `480p`, `720p` | 4–15s | **$0.0225/s** · **$0.048/s** *(44%/40% below BytePlus Mini)* | Non-real-person (up to 9 img) | Lowest-cost motion & anime/product drafts (`$0.11` / 5s inside `$0.20` free trial) |
| `seedance-2.0-mini` | `480p`, `720p` | 4–15s | **$0.028/s** · **$0.059/s** *(20% below official)* | **Yes** (https URL or `asset://`) | Real-person storyboard & e-commerce model drafts (`$14` per 100 × 5s clips) |
| `seedance-2.0-fast` | `480p`, `720p` | 4–15s | **$0.050/s** · **$0.106/s** *(10% below official)* | **Yes** (https URL or `asset://`) | Higher-coherence 720p social drafts & persistent `asset://` character series |
| `seedance-2.0` | `480p`, `720p`, `1080p` | 4–15s | **$0.075 / $0.161 / $0.401 per s** | **Yes** (https URL or `asset://`) | Classic 4–15s 1080p character-locked clips (99.5% 30d success rate) |
| `seedance-2.5-flash` | `480p`, `720p` | 4–30s (`-1`) | **$0.091/s** · **$0.195/s** | `asset://` · 20 multimodal refs | 30s multi-reference drafts & video edit/extend (`$0.056/$0.119/s` w/ ref video) |
| `seedance-2.5-lite` | `720p` | 15s or 30s | **$2.50 flat / clip** (`$0.083/s` at 30s) | Up to 9 ref images | Fixed-budget 30s 720p narrative scenes |
| `seedance-2.5` | `480p`, `720p`, `1080p` | 4–30s (`-1`) | **$0.120 / $0.270 / $0.669 per s** | `asset://` · 50 multimodal refs | 30s long shots requiring persistent `asset://` IDs |
| `seedance-2.6-flash` | `720p`, `1080p` | 4–30s (`-1`) | **~$0.102/s** · **~$0.207/s** *(-50.6% to -60.0% vs EvoLink)* | Public https URLs · **20 refs** | High-throughput 1080p multi-cut delivery (`0.6s` cut precision) & video editing |
| `seedance-2.6` | `720p`, `1080p`, **`4k`** | 4–30s (`-1`) | **~$0.254 / ~$0.630 / ~$1.023 per s** *(-18% to -19% vs EvoLink)* | Public https URLs · **50 refs** | Flagship **native 4K** & 50-asset (`30 img + 10 vid + 10 aud`) cinema masters |

---

## 3. Token Settlement Formula & Reference-Video Break-Even Rule

Underneath per-second estimates, Seedance 2.6, 2.5, and Official 2.0 tiers settle on exact delivered output tokens:

$$\text{Tokens} = \frac{(\text{Input Video Seconds} + \text{Output Video Seconds}) \times \text{Width} \times \text{Height} \times 24}{1024}$$

- **Estimated 16:9 tokens per second:** `480p ≈ 9,607`, `720p ≈ 21,737`, `1080p ≈ 49,200`, `4K ≈ 196,800`.
- **`Seedance 2.6` / `2.6 Flash` USD per 1M tokens (updated 2026-12-23):**
  - `seedance-2.6`: `720p $11.7` (`withVideo $7.0`) · `1080p $12.8` (`withVideo $7.7`) · `4K $5.2` (`withVideo $3.2`)
  - `seedance-2.6-flash`: `720p $4.7` (`withVideo $2.8`) · `1080p $4.2` (`withVideo $2.5`)
- **Critical `withVideo` billing trap:** Passing a reference video (`reference_video_urls` for motion reference, localized scene editing, or clip extension) switches to the lower `withVideo` per-token rate **but bills `(input_video_seconds + output_seconds)`**. Trim your reference video to the exact 3–5s motion segment you need before submitting so you never pay for unused input seconds.

---

## 4. Honest Competitor & Model Trade-Offs (When NOT to Pick Seedance)

- **Need 35–45s single-pass shots or 2D cel-shaded anime sakuga (`12fps on-twos`):** Pick **`kling-4.5`** (`3–45s`, `$0.065/s` 480p draft w/ 14-day `draft_task_id` upgrade to `$0.25/s` 1080p). Seedance caps single passes at `30s`.
- **Need 60s single-pass 2K video with `0.1s` `[0.0s]` timestamp cuts:** Pick **`pixverse-v7`** (`3–60s`, `$0.043–$0.32/s`, `$0` audio/ref fee).
- **Need 720p talking-actor UGC ads at the lowest single-stage price:** Pick **`muse-video-2`** (`$0.037/s`, `$0` input video fee).
- **Need native 4K resolution, `0.6s` multi-shot director rhythm cuts, localized in-video object/audio editing, or 20–50 simultaneous multimodal references:** **Seedance 2.6 / 2.6 Flash** wins decisively.

---

## 5. Zero-Dependency Python Two-Stage Router (`2.0 Mini` → `2.6 / 2.6 Flash`)

```python
import os, time, requests

API_KEY = os.environ["APIMODELS_API_KEY"]
ENDPOINT = "https://api.apimodels.app/v1/video/generations"
HEADERS = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}


def run_seedance(model: str, prompt: str, resolution: str, duration: int = 5, refs: list[str] | None = None) -> dict:
    payload = {
        "model": model,
        "prompt": prompt,
        "resolution": resolution,
        "aspect_ratio": "16:9",
        "duration": duration,
        "generate_audio": True,
    }
    if refs:
        payload["reference_image_urls"] = refs

    resp = requests.post(ENDPOINT, headers=HEADERS, json=payload, timeout=30)
    resp.raise_for_status()
    task_id = resp.json()["data"]["taskId"]

    while True:
        status = requests.get(ENDPOINT, headers=HEADERS, params={"task_id": task_id}, timeout=30).json()["data"]
        if status["state"] == "completed":
            return status
        if status["state"] == "failed":
            raise RuntimeError(f"Task {task_id} failed ($0.00 charged): {status.get('error')}")
        time.sleep(4)


if __name__ == "__main__":
    PROMPT = (
        "[Shot 1 0.0s-2.2s] Close-up of rain hitting a brass wristwatch on a dark stone railing. "
        "[Shot 2 2.2s-5.0s] Snap whip-pan to a courier sprinting across a neon crosswalk at dusk; crisp footsteps and thunder."
    )
    # Stage 1: $0.14 5s 480p draft (works inside $0.20 free signup balance)
    draft = run_seedance("seedance-2.0-mini", PROMPT, resolution="480p", duration=5)
    print("Stage 1 draft ready:", draft["videos"][0]["url"])

    # Stage 2: Promote approved prompt to 1080p Seedance 2.6 Flash (~$1.04) or 4K Seedance 2.6 (~$5.12)
    master = run_seedance("seedance-2.6-flash", PROMPT, resolution="1080p", duration=5)
    print("Stage 2 1080p master ready:", master["videos"][0]["url"])
```
