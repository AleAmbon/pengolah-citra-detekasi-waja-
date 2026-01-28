# AI Vision Pro - Webcam Detection

A modern, real-time webcam detection system built with Flask and OpenCV.

## Features

- **Real-time Streaming**: Low-latency video streaming from webcam to browser.
- **AI Detection**: Automatic face detection using Haar Cascades.
- **Premium UI**: Dark-themed glassmorphism design with smooth animations.
- **Responsive Control**: Refresh and status monitoring out of the box.

## Project Structure

```text
webcam_detection/
├── app.py                  # Main Flask application
├── camera.py               # OpenCV Camera handling
├── detector.py             # Face detection logic
├── requirements.txt        # Dependencies
├── static/
│   ├── css/style.css       # Premium CSS
│   └── js/script.js        # UI Interactions
└── templates/
    └── index.html          # Web interface
```

## Setup & Run

1. **Install requirements**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the application**:
   ```bash
   python app.py
   ```
3. **Open in browser**:
   Navigate to `http://localhost:5000`
