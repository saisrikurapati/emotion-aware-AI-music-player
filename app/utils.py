"""
Utility helpers: map detected emotions to moods, simple smoothing and persistence.
"""
from collections import deque
from typing import Deque, List

# Map common emotion labels (from FER) to our playlists/moods
EMOTION_TO_MOOD = {
    "angry": "angry",
    "disgust": "angry",
    "fear": "calm",
    "happy": "happy",
    "sad": "sad",
    "surprise": "energetic",
    "neutral": "neutral"
}

class EmotionSmoother:
    def __init__(self, window:int = 7):
        self.window = window
        self.q: Deque[str] = deque(maxlen=window)

    def add(self, emotion:str):
        self.q.append(emotion)

    def majority(self) -> str:
        if not self.q:
            return "neutral"
        counts = {}
        for e in self.q:
            counts[e] = counts.get(e, 0) + 1
        return max(counts.items(), key=lambda kv:kv[1])[0]

def map_emotion_to_mood(emotion:str) -> str:
    return EMOTION_TO_MOOD.get(emotion.lower(), "neutral")