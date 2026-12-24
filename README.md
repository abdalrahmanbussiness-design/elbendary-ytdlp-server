# ElBendary yt-dlp server

Small FastAPI service that downloads a video from a social link (YouTube / Facebook / Instagram / TikTok) and returns the MP4 file. Used by the **ستيكرات البنداري** Android app's "هات من لينك سوشيال 🔗" button.

## Endpoints
- `GET /` — health check: `{"status":"ok"}`
- `POST /download` with JSON `{"url":"https://..."}` — returns the video file (`video/mp4`).
  - max file size 25 MB, max height 480p, no playlists, 60 s timeout.

## Deploy on Render (free)
1. Open https://render.com/deploy?repo=https://github.com/abdalrahmanbussiness-design/elbendary-ytdlp-server and sign in with GitHub.
2. Pick a name, keep the **Free** plan, and press **Apply / Create Web Service**. Render reads `render.yaml` and builds the `Dockerfile` (ffmpeg + yt-dlp included).
3. When the deploy is live, copy the service URL (looks like `https://elbendary-ytdlp.onrender.com`).
4. In the app: press **⚙️** → paste that URL → **حفظ**.

Manual alternative: Render dashboard → **New → Web Service** → connect this repo → Runtime **Docker** → Instance type **Free** → Create.

Notes: on the free plan the service sleeps after ~15 minutes idle, so the first request after a pause takes ~30–60 s. yt-dlp needs updating from time to time; re-deploying picks up the newest version from `requirements.txt`.

## Run locally
```bash
docker build -t elbendary-ytdlp .
docker run -p 8000:8000 elbendary-ytdlp
```
