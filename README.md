```markdown
# Emotion-Aware AI Music Player

An end-to-end, local-first demo that recognizes user emotion from webcam video and plays suitable music to match the detected mood.

Features
- Real-time face+emotion recognition from webcam (uses the FER library / OpenCV).
- Simple playlist manager: map emotions → folders or CSV lists of tracks.
- Music player using pygame.mixer with automatic mood-switching.
- Small on-screen preview (OpenCV window) showing webcam and detected emotion.
- Configurable mapping and safe defaults; privacy-first (local processing only).

This is a demo prototype, not a production product. Always get consent before recording video, and follow privacy regulations.

Quick start (local)
1. Create & activate virtual environment:
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate

2. Install dependencies:
   pip install -r requirements.txt

   Notes:
   - The `fer` library downloads/uses a neural network for emotion recognition.
   - `pygame` is used to play audio files locally; ensure your system audio is working.

3. Prepare music:
   - Create a folder `music/` with subfolders for moods (e.g. `happy/`, `sad/`, `neutral/`, `angry/`, `surprise/`, `fear/`).
   - Put short .mp3 / .wav files in those subfolders.
   - Or edit `data/playlists.csv` to point to specific files.

4. Run the app:
   python -m app.main --playlists data/playlists.csv

   The app will:
   - Open your webcam,
   - Detect faces and estimate emotion scores,
   - Map top emotion to a mood and start playing matching tracks,
   - Update music when emotion changes persistently.

Files
- README.md (this file)
- requirements.txt
- app/
  - main.py             — entrypoint: webcam loop, emotion detection, mood selection
  - emotion_detector.py — wrapper around FER/OpenCV fallback
  - playlist_manager.py — loads playlists and maps moods->tracks
  - music_player.py     — plays tracks using pygame with simple controls
  - utils.py            — helpers (mapping emotions → moods, smoothing)
- data/playlists.csv    — example CSV mapping mood -> path (or point to music folders)

Privacy & Ethics
- All image processing is local (no cloud calls) by default. Do NOT commit recordings or PII.
- Ask for consent before activating webcam. Add visual indicator when camera is active.
- Emotion recognition models are fallible and culturally biased. Use cautiously — do not base important decisions solely on automated emotion outputs.

Next improvements you can make
- Add GUI (Tkinter / PyQt) with track controls, volume and playlists editor.
- Replace FER with a custom fine-tuned model for your user population.
- Add smoothing / HMM to reduce flicker, and offline calibration per-user.
- Add crossfade & gapless playback, or integrate Spotify/streaming APIs (with proper auth).

Enjoy the demo — the core files are below.
```