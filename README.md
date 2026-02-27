# YouTube Video Downloader

A simple Python script to download YouTube videos to your machine.
Uses [yt-dlp](https://github.com/yt-dlp/yt-dlp) under the hood and runs inside an isolated virtual environment.

---

## Requirements

- Python 3.8 or newer (`python3 --version` to check)
- macOS / Linux / Windows (WSL)

---

## Quick Start

### 1. Clone or download the repo

```zsh
git clone <your-repo-url>
cd ytbe_download
```

### 2. Paste your YouTube URL

Open [download.py](download.py) and replace the placeholder on this line:

```python
VIDEO_URL = "https://www.youtube.com/watch?v=XXXXXXXXXXX"   # <-- replace this
```

### 3. Run the setup + download script

```zsh
chmod +x setup.sh   # only needed once
./setup.sh
```

`setup.sh` will automatically:
1. Create a `.venv/` virtual environment (first run only)
2. Install `yt-dlp` and `certifi` inside the venv
3. Run `download.py` and save the video to the `downloads/` folder

---

## Subsequent Downloads

After the first run the venv already exists.
Just update `VIDEO_URL` in [download.py](download.py) and run again:

```zsh
./setup.sh
```

Or activate the venv manually and run the script directly:

```zsh
source .venv/bin/activate
python download.py
```

---

## Project Structure

```
ytbe_download/
├── download.py      # Main script — edit VIDEO_URL here
├── setup.sh         # One-command setup & run
├── requirements.txt # Python dependencies
├── downloads/       # Output folder (created automatically)
└── README.md
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `SSL: CERTIFICATE_VERIFY_FAILED` | Already handled — the script patches SSL to use `certifi`. If it persists, run `pip install --upgrade certifi` inside the venv. |
| No audio / QuickTime can't open | Already handled — the script forces H.264 (`avc1`) video + AAC (`mp4a`) audio, which are natively supported by QuickTime and macOS. |
| `command not found: python3` | Install Python 3 from [python.org](https://www.python.org/downloads/) |
| Video unavailable / age-restricted | Some videos cannot be downloaded due to YouTube restrictions. |

---

## License

MIT
