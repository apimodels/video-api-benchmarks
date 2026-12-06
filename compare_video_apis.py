import concurrent.futures
import os
import time
import requests

BASE = "https://api.apimodels.app/v1"
KEY = os.environ.get("APIMODELS_API_KEY", "")
if not KEY:
    raise SystemExit("Set APIMODELS_API_KEY before running compare_video_apis.py")

HEADERS = {"Authorization": f"Bearer {KEY}"}
PROMPT = "A handcrafted ceramic teacup steaming on a rain-streaked wooden windowsill at dusk, gentle rain ambience"
MODELS = [
    "grok-imagine-video-1.5-lite",
    "grok-imagine-video-1.5",
    "kling-4.0-flash",
    "seedance-2.5",
    "veo-3.1-fast-hd",
    "minimax-h3-lite",
]


def run_model(model: str) -> dict:
    t0 = time.time()
    r = requests.post(
        f"{BASE}/video/generations",
        headers=HEADERS,
        json={"model": model, "prompt": PROMPT},
        timeout=30,
    )
    r.raise_for_status()
    req_id = r.headers.get("x-apimodels-request-id")
    task_id = r.json()["data"]["taskId"]

    while True:
        d = requests.get(
            f"{BASE}/video/generations",
            headers=HEADERS,
            params={"task_id": task_id},
            timeout=30,
        ).json()["data"]
        if d["state"] in ("completed", "failed"):
            elapsed = round(time.time() - t0, 1)
            cost = None
            if req_id:
                rec = requests.get(f"{BASE}/records/{req_id}", headers=HEADERS, timeout=15).json()
                cost = rec.get("data", {}).get("cost")
            return {
                "model": model,
                "state": d["state"],
                "elapsed_s": elapsed,
                "cost_usd": cost,
                "urls": d.get("resultUrls"),
            }
        time.sleep(5)


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(MODELS)) as pool:
        for result in pool.map(run_model, MODELS):
            print(result)
