# AI CCTV Investigation Agent

Search hours of CCTV footage by typing what you want to find — for example, `person with black bag` — instead of watching recordings manually.

> Prototype: local-first, runs on your own computer, no cloud required.

## Features
- **Detection (YOLO):** finds people, bags, vehicles and other objects.
- **Tracking (OpenCV + IoU):** track ID follows each object across frames.
- **Indexing (SQLite):** timestamp, camera ID, object type, track ID, confidence.
- **Search:** type `person with black bag` or `car`, get matching timestamps.
- **Clip export + PDF report.**
- **Local:** full system on your computer, footage stays with you.

## Install
```bash
python -m venv .venv
pip install -r requirements.txt
```
YOLO weights download on first run.

## Usage
```bash
python -m src.agent index --video footage.mp4 --camera CAM-01 --db events.db
python -m src.agent search --db events.db --query "person with black bag"
python -m src.agent export --video footage.mp4 --at 125 --out clip.mp4
python -m src.agent report --db events.db --query "person with black bag" --out report.pdf
python tests/test_search.py
```

## Roadmap
- Visual description matching (Ollama), web dashboard, multi-camera, privacy blur, RTSP streams.

## Disclaimer
Prototype for education and legitimate review of footage you own/are authorised to review. Verify results, follow privacy laws.
