from deepface import DeepFace
import cv2

class EmotionDetector:
    def __init__(self):
        pass

    def detect(self, frame):
        try:
            # DeepFace emotion analysis
            result = DeepFace.analyze(
                frame,
                actions=["emotion"],
                enforce_detection=False
            )

            # Extract dominant emotion
            emotion = result[0]["dominant_emotion"].lower()

            # Extract face bounding box
            region = result[0]["region"]
            box = (region["x"], region["y"], region["w"], region["h"])

            return {
                "dominant_emotion": emotion,
                "face_box": box
            }

        except Exception:
            # If detection fails (no face or model issue)
            return {
                "dominant_emotion": "neutral",
                "face_box": None
            }
