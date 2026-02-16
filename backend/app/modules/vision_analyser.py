import cv2, os
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from typing import Dict, Any

class VisionAnalyzer:
    def __init__(self):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, "../models/face_detector.tflite")

        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.FaceDetectorOptions(base_options=base_options)
        self.detector = vision.FaceDetector.create_from_options(options)

        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

    def is_ready(self):
        return True

    def analyze(self, path: str) -> Dict[str, Any]:
        img = cv2.imread(path)
        if img is None: return {"face_detected": False}

        # Convert to MediaPipe Image object
        rgb_frame = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        
        # Detect faces
        detection_result = self.detector.detect(mp_image)
        
        f = {
            "face_detected": len(detection_result.detections) > 0,
            "num_faces": len(detection_result.detections),
            "expression": "neutral",
            "has_glasses": False,
            "lighting_quality": "good",
            "background_clutter": "moderate",
            "pose_type": "portrait"
        }

        if f["face_detected"]:
            # Check if it's a "selfie" (face takes up a lot of the frame)
            bbox = detection_result.detections[0].bounding_box
            face_ratio = (bbox.width * bbox.height) / (img.shape[0] * img.shape[1])
            f["pose_type"] = "selfie" if face_ratio > 0.1 else "portrait"

        # Lighting & Glasses (OpenCV fallback)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        if gray.mean() < 60: f["lighting_quality"] = "dim"
        
        self.eye_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_eye_tree_eyeglasses.xml"
)


        return f