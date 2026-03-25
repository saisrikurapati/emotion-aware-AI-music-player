"""
music_player.py

Simple music player using pygame.mixer. Supports:
- play_track(path, loop=False)
- stop()
- set_volume(vol)
- is_playing()

This is intentionally simple; for production use consider an audio library with better features.
"""
import pygame
import threading
import time
from pathlib import Path
from typing import Optional

class MusicPlayer:
    def __init__(self, volume: float = 0.8):
        pygame.mixer.init()
        pygame.mixer.music.set_volume(volume)
        self._lock = threading.Lock()
        self._current = None

    def play_track(self, path: str, loop: bool = False):
        with self._lock:
            p = Path(path)
            if not p.exists():
                raise FileNotFoundError(f"Track not found: {path}")
            try:
                pygame.mixer.music.load(str(p))
                pygame.mixer.music.play(-1 if loop else 0)
                self._current = p
            except Exception as e:
                raise RuntimeError(f"Failed to play {path}: {e}")

    def stop(self):
        with self._lock:
            pygame.mixer.music.stop()
            self._current = None

    def set_volume(self, vol: float):
        vol = max(0.0, min(1.0, vol))
        pygame.mixer.music.set_volume(vol)

    def is_playing(self) -> bool:
        return pygame.mixer.music.get_busy()

    def current_track(self) -> Optional[str]:
        return str(self._current) if self._current else None