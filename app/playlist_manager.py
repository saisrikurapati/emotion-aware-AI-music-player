"""
playlist_manager.py

Simple manager that maps moods to lists of file paths.

CSV format (data/playlists.csv):
mood,path
happy,music/happy/song1.mp3
happy,music/happy/song2.mp3
sad,music/sad/song1.mp3

API:
- PlaylistManager(csv_path="data/playlists.csv")
- get_tracks_for_mood(mood) -> list[path]
- get_random_track_for_mood(mood) -> path or None
"""
from pathlib import Path
import csv
import random
from typing import List, Optional, Dict

class PlaylistManager:
    def __init__(self, csv_path: str = "data/playlists.csv"):
        self.csv_path = Path(csv_path)
        self.playlists = {}  # mood -> list of paths
        self.reload()

    def reload(self):
        self.playlists = {}
        if not self.csv_path.exists():
            return
        with self.csv_path.open(newline="", encoding="utf-8") as f:
            r = csv.DictReader(f)
            for row in r:
                mood = row.get("mood", "").strip().lower()
                path = row.get("path", "").strip()
                if not mood or not path:
                    continue
                self.playlists.setdefault(mood, []).append(path)

    def get_tracks_for_mood(self, mood: str) -> List[str]:
        return list(self.playlists.get(mood.lower(), []))

    def get_random_track_for_mood(self, mood: str) -> Optional[str]:
        tracks = self.get_tracks_for_mood(mood)
        if not tracks:
            return None
        return random.choice(tracks)

    def add_entry(self, mood: str, path: str):
        mood = mood.lower()
        self.playlists.setdefault(mood, []).append(path)
        # append to CSV
        self.csv_path.parent.mkdir(parents=True, exist_ok=True)
        write_header = not self.csv_path.exists()
        with self.csv_path.open("a", newline="", encoding="utf-8") as f:
            fieldnames = ["mood","path"]
            w = csv.DictWriter(f, fieldnames=fieldnames)
            if write_header:
                w.writeheader()
            w.writerow({"mood": mood, "path": path})