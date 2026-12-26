# Real-Time Object Detector

Object detection with YOLOE-26 and on-demand identification using the Gemini API.

## Features
- Live webcam detection on a laptop (`detect.py`)
- Photo identification from a phone on the same network (`app.py`)

## Setup (Windows)
pip install -r requirements.txt
set GEMINI_API_KEY=your_own_key

## Run
Laptop: python detect.py (a = identify, q = quit)
Phone: python app.py, then open http://<laptop-ip>:5000
