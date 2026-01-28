from flask import Flask, render_template, Response, jsonify
from camera import VideoCamera
from detector import Detector
import cv2
import os
from datetime import datetime

app = Flask(__name__)
camera = VideoCamera()
detector = Detector()

@app.route('/')
def index():
    return render_template('index.html')

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame is None:
            break
        
        # Apply detection
        frame = detector.detect(frame)
        
        # Encode as JPEG
        ret, jpeg = cv2.imencode('.jpg', frame)
        if not ret:
            continue
            
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + jpeg.tobytes() + b'\r\n\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(gen(camera),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/capture')
def capture():
    frame = camera.get_frame()
    if frame is not None:
        # Apply detection before saving so the photo has the boxes
        frame = detector.detect(frame)
        
        # Ensure captures directory exists
        if not os.path.exists('static/captures'):
            os.makedirs('static/captures')
            
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"capture_{timestamp}.jpg"
        filepath = os.path.join('static/captures', filename)
        
        cv2.imwrite(filepath, frame)
        return jsonify({"status": "success", "filename": filename, "url": f"/static/captures/{filename}"})
    return jsonify({"status": "error", "message": "Failed to capture image"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
