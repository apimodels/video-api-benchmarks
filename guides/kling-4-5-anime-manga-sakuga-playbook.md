# Kling 4.5 2D Anime, Sanmenzu Turnaround & Manga-to-Anime Production Playbook (202-Clip Empirical Benchmark)

> **Empirical Dataset**: Distilled from **202 real Kling 4.5 anime & stylized clips** (`11.6M+` X views, `178` Japanese creators) and live production testing on [APIMODELS](https://apimodels.app/kling-4-5-anime).
> - **Interactive 2D Anime & Sakuga Studio (`$0.20` Free Trial)**: <https://apimodels.app/kling-4-5-anime> (JA: <https://apimodels.app/ja/kling-4-5-anime>)
> - **2-Stage Manga & Webtoon to Anime Studio (`$0.042` Cel Colorize + `$0.125/3s` Voice Video = `$0.167`)**: <https://apimodels.app/manga-to-anime> (JA: <https://apimodels.app/ja/manga-to-anime>)
> - **Komiko vs DomoAI vs Vidu vs APIMODELS Cost Teardown**: <https://apimodels.app/compare/komiko-domoai-vidu-anime-alternative>
> - **Zero-VRAM Official ComfyUI Registry Package**: [`comfyui-kling-4-5`](https://registry.comfy.org/publishers/apimodels/nodes/comfyui-kling-4-5) · **Official n8n Node**: [`@apimodels/n8n-nodes-apimodels`](https://www.npmjs.com/package/@apimodels/n8n-nodes-apimodels)

---

## 1. Why Single Dramatic Illustrations Drift — and Why Flat `Sanmenzu` (3-View Turnaround Sheets) Lock Character Identity Across 45s

When an artist passes a heavily rim-lit dramatic illustration into an image-to-video engine, the baked rim light adheres to the cheek surface during 180-degree head turns, warping facial geometry.

**Studio Fix**: Generate a **pure white (`#FFFFFF`), flat-lit 1-shadow cel (`anime-nuri`) turnaround sheet** via `nano-banana-3` (`1K $0.042`) or `kling-image-4.0` (`2K $0.0628`) first:

```text
2D Japanese TV anime character turnaround reference sheet (sanmenzu), front full-body view, 90-degree side profile view, back full-body view, plus 3 close-up facial expression callouts (neutral, fierce battle glare, gentle smile) of the exact same original character on one horizontal 16:9 sheet. Crisp hand-drawn black ink lineart, flat 1-shadow cel shading (anime-nuri), pure solid white studio background (#FFFFFF), uniform flat lighting, zero cast shadows, zero 3D CGI, zero text watermarks.
```

---

## 2. The 10-Term Japanese Sakuga & Compositing Token Dictionary (Eliminating 60fps "AI Slop")

| Japanese Production Term | Visual Effect | Verified Kling 4.5 English Tokens | Never Include (Triggers 3D Drift) |
|---|---|---|---|
| **2コマ打ち / 3コマ打ち** | Authentic 12fps/8fps stepped cel pose holds | `12fps on-twos limited animation timing, stepped cel keyframe holds` | `smooth 60fps, hyper-fluid interpolation` |
| **タメツメ** | 1.5s coiled stillness -> 2-frame explosive lunge | `coiled anticipation hold (tame) snapping into abrupt 2-frame dash (tsume)` | `continuous fast fighting throughout` |
| **金田パース / インパクトフレーム** | 2-to-4-frame monochrome ink flash at blade clash | `2-frame high-contrast monochrome impact flash, radial ink shockwave` | `photorealistic lens flare explosion` |
| **オバケ (スミア)** | Hand-drawn elongated motion smears on swings | `hand-drawn 2D motion smear frames (obake), directional speed lines` | `heavy optical camera motion blur` |
| **つけPAN** | Lateral camera track across wide painted gouache background | `lateral follow-pan (tsuke-pan) over painted multiplane gouache background` | `3D drone flythrough` |
| **回り込み (背動)** | 120–180° arc orbit without 3D nose/jaw morphing | `2D sakuga background rotation (mawarikomi), strict cel facial proportion lock` | `photoreal 3D head scan turntable` |
| **口パク (3枚口)** | Clean closed / half-open / open anime seiyuu mouth flaps | `clean 3-frame anime mouth flap lip-sync speaking in Japanese: "..."` | `hyper-realistic wet teeth articulation` |
| **アニメ塗り (1影・2影)** | Hard-edged cel shadow boundaries | `hard-edge 2-tone cel shading (anime-nuri), crisp black/sepia ink linework` | `subsurface skin scattering, octane render` |
| **撮影処理** | ufotable / Shinkai optical halation, rim bloom & Tyndall dust | `theatrical anime compositing (satsuei-shori), rim light halation bloom` | `raw unlit flat fill` |
| **中割り (原画 A→B)** | Bounded pose transition between two keyframes | Pass both `first_frame_url` + `last_frame_url` | Leaving complex flips to unanchored T2V |

---

## 3. Two-Stage Black-and-White Manga / Webtoon to Voiced Color Anime Pipeline (`$0.167` Total)

Raw B&W manga scans fail in single-step I2V because dialogue bubbles (`吹き出し`) float like balloons and halftone screentones (`スクリーントーン`) shimmer with moiré noise at 24fps.

1. **Step 1 — Clean-Plate & `アニメ塗り` Cel Colorization (`nano-banana-3`, 1K `$0.042`)**: strips text clutter, replaces halftone dot matrices with solid 2-tone cel color blocks, and outpaints tall `2:3` panels to `16:9` or `9:16`.
2. **Step 2 — 12fps On-Twos Sakuga + Japanese Voice (`kling-4.5`, 3s 480p `$0.125` promo through Dec 21)**: animates the colored cel frame with stereo foley and lip-sync (`$0.042 + $0.125 = $0.167`, covered 100% by the `$0.20` free signup credit at <https://apimodels.app/manga-to-anime>).
3. **Step 3 — Action Moderation Failover & 1080p Promotion**: if katana/explosion panels hit `CONTENT_MODERATION` (`$0.00` charged), fall back automatically to `wan-3.0-spicy`; promote winning `480p` drafts to frame-locked `1080p` via `draft_task_id` (`$0.16745/s` promo).
