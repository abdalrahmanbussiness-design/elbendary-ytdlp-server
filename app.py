import os
import tempfile
import subprocess
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="ElBendary Stickers Video Server")

class DownloadRequest(BaseModel):
    url: str

@app.get("/")
def health():
    return {"status": "ok", "service": "ElBendary yt-dlp server"}

@app.post("/download")
def download_video(req: DownloadRequest):
    url = req.url.strip()
    if not url.startswith(("http://", "https://")):
        raise HTTPException(status_code=400, detail="Invalid URL")

    tmp_dir = tempfile.mkdtemp(prefix="bendary_")
    out_tpl = os.path.join(tmp_dir, "clip.%(ext)s")
    cmd = [
        "yt-dlp",
        "-f", "mp4[height<=480]/best[height<=480]/best",
        "--max-filesize", "25M",
        "--no-playlist",
        "-o", out_tpl,
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if proc.returncode != 0:
        raise HTTPException(status_code=422, detail=proc.stderr[-300:] or "Download failed")

    files = [os.path.join(tmp_dir, x) for x in os.listdir(tmp_dir)]
    if not files:
        raise HTTPException(status_code=500, detail="No output file")

    return FileResponse(files[0], media_type="video/mp4", filename="clip.mp4")
