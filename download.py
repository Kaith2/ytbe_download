import ssl
import certifi
import yt_dlp
import os

# ── macOS SSL fix ─────────────────────────────
# Python on macOS often ships without system CA certs.
# This patches ssl to use the certifi bundle instead.
_orig_ctx = ssl.create_default_context
def _patched_ctx(*args, **kwargs):
    kwargs.setdefault("cafile", certifi.where())
    return _orig_ctx(*args, **kwargs)
ssl.create_default_context = _patched_ctx
# ──────────────────────────────────────────────

# ─────────────────────────────────────────────
#  PASTE YOUR YouTube URL(s) HERE
# ─────────────────────────────────────────────
VIDEO_URL = "https://www.youtube.com/watch?v=VhGNhwOtbVs"   # <-- replace this
# ─────────────────────────────────────────────

# Where downloaded files will be saved
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "downloads")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# yt-dlp options
# - H.264 + AAC for full QuickTime / macOS compatibility
# - falls back to best available if H.264 is not offered
# - saves as MP4
ydl_opts = {
    # Prefer H.264 (avc1) video + AAC (mp4a) audio — both natively playable in QuickTime
    "format": (
        "bestvideo[vcodec^=avc1][ext=mp4]+bestaudio[acodec^=mp4a][ext=m4a]"
        "/bestvideo[vcodec^=avc1]+bestaudio[acodec^=mp4a]"
        "/bestvideo[ext=mp4]+bestaudio[ext=m4a]"
        "/best[ext=mp4]/best"
    ),
    "outtmpl": os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
    "merge_output_format": "mp4",
    "noplaylist": True,          # download only the single video, not the whole playlist
    "progress_hooks": [],
}


def download(url: str) -> None:
    """Download a single YouTube video to the downloads/ folder."""
    print(f"\n Downloading: {url}")
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        title = info.get("title", "video")
    print(f"\n Done! Saved to: {OUTPUT_DIR}/{title}.mp4")


if __name__ == "__main__":
    if "XXXXXXXXXXX" in VIDEO_URL:
        print("ERROR: Please replace VIDEO_URL in download.py with a real YouTube link.")
    else:
        download(VIDEO_URL)
