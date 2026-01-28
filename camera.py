import cv2

class VideoCamera:
    def __init__(self):
        # Initialize the camera (0 is usually the default camera)
        self.video = cv2.VideoCapture(0)

    def __del__(self):
        # Release the camera when the object is destroyed
        if self.video.isOpened():
            self.video.release()

    def get_frame(self):
        # Capture frame-by-frame
        success, frame = self.video.read()
        if not success:
            return None
        return frame
