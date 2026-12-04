# Veo 3.1 API Pricing & Practical Guide (2026)

Compare all three Veo 3.1 tiers via unified `POST https://api.apimodels.app/v1/video/generations` without Google Cloud / Vertex AI IAM setup:

| Tier | Model ID | Official List | APIMODELS Price | Savings | 100-Clip Total (Official vs APIMODELS) |
|---|---|---:|---:|---:|---:|
| Veo 3.1 Fast HD (720p) | `veo-3.1-fast-hd` | $0.80 / clip | **$0.08 / clip** | **-90%** | $80.00 vs **$8.00** |
| Veo 3.1 Fast Full HD (1080p) | `veo-3.1-fast-fhd` | $0.96 / clip | **$0.088 / clip** | **-91%** | $96.00 vs **$8.80** |
| Veo 3.1 Full HD (1080p 8s + audio) | `veo-3.1` | $3.20 / clip | **$1.00 / clip** | **-69%** | $320.00 vs **$100.00** |

Failed tasks (timeouts, upstream errors, moderation rejections) always bill **$0**, and exact settled charges are queryable via `x-apimodels-request-id` → `GET /v1/records/{id}`.

Live pricing & docs: [apimodels.app/access/veo-3-1-api-pricing](https://apimodels.app/access/veo-3-1-api-pricing) · [apimodels.app/compare/ai-video-api-pricing](https://apimodels.app/compare/ai-video-api-pricing)
