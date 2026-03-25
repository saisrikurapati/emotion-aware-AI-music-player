#!/usr/bin/env python3
"""
Emotion-Aware Music Player (Fixed Version)
- Plays song immediately when mood changes
- No delay / timing issue
"""

import argparse
import time
import cv2
from app.emotion_detector import EmotionDetector
from app.playlist_manager import PlaylistManager
from app.music_player import MusicPlayer
from app.utils import EmotionSmoother, map_emotion_to_mood

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--playlists", default="data/playlists.csv")
    parser.add_argument("--camera", type=int, default=0)
    parser.add_argument("--volume", type=float, default=0.8)
    args = parser.parse_args()

    detector = EmotionDetector()
    pm = PlaylistManager(args.playlists)
    player = MusicPlayer(volume=args.volume)
    smoother = EmotionSmoother(window=7)

    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        print("Camera not found.")
        return

    last_mood = None

    print("Starting Emotion-Aware Music Player. Press 'q' to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            res = detector.detect(frame)
            emotion = res.get("dominant_emotion", "neutral")

            # Smoothen emotion to avoid flickering
            smoother.add(emotion)
            stable_emotion = smoother.majority()

            # Convert emotion → mood
            mood = map_emotion_to_mood(stable_emotion)

            # If mood changed → play new track immediately
            if mood != last_mood:
                track = pm.get_random_track_for_mood(mood)
                if track:
                    try:
                        player.play_track(track)
                        print(f"[PLAYING] Mood = {mood} → {track}")
                    except Exception as e:
                        print("[ERROR] Failed to play track:", e)

                last_mood = mood

            # --- Draw text on camera window ---
            cv2.putText(frame, f"Emotion: {stable_emotion}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)

            cv2.putText(frame, f"Mood: {mood}", (10, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2)

            if player.current_track():
                cv2.putText(frame, f"Playing: {player.current_track()}", (10, 90),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

            # Draw face box
            box = res.get("face_box")
            if box:
                x, y, w, h = box
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)

            cv2.imshow("Emotion-Aware Music Player", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

            time.sleep(0.01)

    finally:
        player.stop()
        cap.release()
        cv2.destroyAllWindows()
        print("Goodbye.")

if __name__ == "__main__":
    main()
