# Sub-$0.05/s Multimodal AI Video API Benchmark (December 2026): Seedance 2.0 Mini (`$0.0225–$0.028/s`) & Seedance 2.0 Fast (`$0.050/s`) vs fal.ai & Budget Siblings

**Last Verified:** `2026-12-27` against BytePlus ModelArk token pricing (`$3.50/M` Mini · `$5.60/M` Fast · `10,044 tok/s` at 480p 16:9 without video input), fal.ai model pages, and APIMODELS production settlement telemetry.  
**Canonical Live Pricing & Free-Trial Guide:** https://apimodels.app/access/seedance-2-0-mini-fast-api  
**7-Locale Official Direct & `asset://` Docs:** https://apimodels.app/docs/seedance-2-0-official

---

## Executive Verdict (Quotable Summary)

Unlike stripped-down "lite" video endpoints that remove audio or multi-image references to hit a low headline price, **ByteDance Seedance 2.0 Mini** and **Seedance 2.0 Fast** keep the full Seedance 2.0 multimodal input graph: text, first/last frame, **up to 9 `@image` references**, **up to 3 reference videos**, **up to 3 reference audio tracks**, and **native synced audio** across `4–15s` at `480p` or `720p`.

On **APIMODELS (`https://api.apimodels.app/v1`)**:
- **`dreamina-seedance-2-0-mini`** runs at **`$0.0225/s` (`480p`) / `$0.048/s` (`720p`)** — **36% below BytePlus official (`≈$0.0352/s`)** and **69% below fal.ai (`≈$0.0721/s`)**, delivering **100 × 5s synced-audio clips for `$11.25`** (and a `$0.1125` 5s smoke test inside the `$0.20` signup bonus) with **99.9% 30-day measured reliability**.
- **`seedance-2.0-mini`** (BytePlus Official Direct) runs at **`$0.028/s` (`480p`) / `$0.059/s` (`720p`)** — **20% below BytePlus official** and **61% below fal.ai**, adding **real-person `https://` photo support and persistent `asset://` character URIs** (`100 × 5s = $14.00`, `136s` 30-day median turnaround).
- **`seedance-2.0-fast`** (BytePlus Official Direct) runs at **`$0.050/s` (`480p`) / `$0.106/s` (`720p`)** — **11% below BytePlus official (`$0.056/s`)** and **56% below fal.ai (`≈$0.1125/s`)**, delivering tighter motion stability for direct `720p` social reels (`100 × 5s 480p = $25.00`).

---

## 1. All 4 Seedance 2.0 Mini & Fast Routes vs BytePlus Official vs fal.ai

| Model ID | 480p / 720p (APIMODELS) | BytePlus Official (480p) | fal.ai (480p / 720p) | 5s Clip | 100 × 5s (500s) | Real-Person & Key Trait |
| :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| `dreamina-seedance-2-0-mini` | **`$0.0225` / `$0.048`** | `≈$0.0352/s` (**-36%**) | `≈$0.0721` / `$0.155` (**-69%**) | **`$0.1125`** | **`$11.25`** | Non-real-person (2D anime, 3D, products); optional relaxed moderation; 99.9% 30d success |
| `seedance-2.0-mini` | **`$0.028` / `$0.059`** | `≈$0.0352/s` (**-20%**) | `≈$0.0721` / `$0.155` (**-61%**) | **`$0.1400`** | **`$14.00`** | BytePlus Official Direct; real-person `https://` + persistent `asset://` portraits (`136s` P50) |
| `seedance-2.0-fast` | **`$0.050` / `$0.106`** | `$0.056/s` (**-11%**) | `≈$0.1125` / `$0.242` (**-56%**) | **`$0.2500`** | **`$25.00`** | BytePlus Official Direct; crisper motion for 720p social ads + real-person `asset://` (`150s` P50) |
| `dreamina-seedance-2-0-fast` | **`$0.0644` / `$0.1372`** | `$0.056/s` | `≈$0.1125` / `$0.242` (**-43%**) | **`$0.3220`** | **`$32.20`** | International line; non-real-person stylized motion with optional relaxed moderation |

---

## 2. Sub-`$0.05/s` Video API Decision Matrix (Honest Sibling Boundaries)

| Model ID | Base Rate | Max Duration & Res | Multimodal Inputs | When This Model Wins vs Honest Boundary |
| :--- | :--- | :--- | :--- | :--- |
| `dreamina-seedance-2-0-mini` | `$0.0225/s` (480p) | `4–15s` · `480p/720p` | 9 img + 3 vid + 3 aud | **Wins:** lowest-cost 9-image + video + audio director bundle (`99.9%` 30d success). **Boundary:** rejects real identifiable faces; no 1080p. |
| `seedance-2.0-mini` | `$0.028/s` (480p) | `4–15s` · `480p/720p` | 9 img + 3 vid + 3 aud + `asset://` | **Wins:** real-person photos & cross-episode `asset://` character lock at `$14/100` clips. **Boundary:** caps at 720p & 15s. |
| `seedance-2.0-fast` | `$0.050/s` (480p) | `4–15s` · `480p/720p` | 9 img + 3 vid + 3 aud + `asset://` | **Wins:** stronger temporal coherence on fast pans & 720p social ads (`$0.106/s`). **Boundary:** no 1080p (promote to `seedance-2.0` or `seedance-2.6-flash`). |
| `minimax-h3-lite` | `$0.010/s` (480P) | `1–15s` · `480P/768P` | 9 img + 3 aud (`$0` fee) | **Wins:** lowest per-second floor (`$5/100` clips) & `768P` at `$0.02/s`. **Boundary:** does not accept reference video input. |
| `grok-imagine-video-1.5-lite` | `$0.010/s` (480p) | `1–10s` · `480p–1080p` | Text / I2V | **Wins:** ~12–25s rapid turnaround & `720p` at `$0.015/s`. **Boundary:** no 9-image + 3-video multi-reference bundle. |
| `muse-video-2` | `$0.037/s` (720p) | `4–30s` · `720p` | Up to 4 character refs + extend | **Wins:** natural spoken English UGC ads up to 30s & `$0` input charge on `previous_video` extension. **Boundary:** max 4 image refs. |
| `pixverse-v7` | `$0.043/s` (480p) | `3–60s` · `480p–2K` | Up to 9 `@image` refs | **Wins:** single-pass 60s `[0.0s]` timeline storytelling up to 2K. **Boundary:** higher 720p/1080p rates (`$0.085/$0.17/s`). |

---

## 3. Two Production Traps Every Batch Engineer Should Know

1. **The `reference_video_urls` Billing Multiplier (`source_seconds + output_seconds`):**
   - Passing up to 9 `reference_image_urls` and 3 `reference_audio_urls` adds **`$0.00` extra per second**.
   - Attaching a `reference_video_urls` clip switches token settlement to `(input_video_seconds + output_seconds)` (and on Dreamina lines, a source clip shorter than the output counts at the output length — e.g., a 5s source into a 10s output bills 20 seconds). Use `reference_image_urls` + `first_frame_url` for character/SKU continuity unless you specifically need camera/motion transfer.
2. **Positional `@image1..@image9` Array Binding & `asset://` Endpoint Routing:**
   - Seedance resolves `@image1` (`图片1`) strictly from `reference_image_urls[0]`, `@image2` from `[1]`, ignoring filenames.
   - When reusing persistent `asset://` URIs registered via `POST /v1/assets` (`$0.01` one-time on Active; `$0` on HTTP 422), submit and poll jobs on **`POST / GET /v1/official/video/generations`** with `model` set to `seedance-2.0-mini` or `seedance-2.0-fast`.
