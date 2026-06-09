"""
AUDIOIST
PART OF JK'S CUSTOM LIBRARIES

This library exists to allow the developer to easily insert music into their program.

External requirements: pygame OR pygame-ce

Created by JK
Copyright 2026
"""
try:
    import pygame.mixer as _mixer
except ModuleNotFoundError:
    raise ImportError("audioist requires pygame. Install it with: pip install pygame")

try:
    _mixer.init()
except Exception as e:
    raise RuntimeError(f"audioist: Audio device unavailable: {e}")


class Music:
    """Long-form background music. Only one track plays at a time."""

    @staticmethod
    def play(path: str, loops: int = -1, fade_in_ms: int = 0) -> None:
        """loops=-1 means infinite. fade_in_ms fades in over N milliseconds."""
        _mixer.music.load(path)
        _mixer.music.play(loops=loops, fade_ms=fade_in_ms)

    @staticmethod
    def stop(fade_out_ms: int = 0) -> None:
        if fade_out_ms:
            _mixer.music.fadeout(fade_out_ms)
        else:
            _mixer.music.stop()

    @staticmethod
    def pause() -> None:
        _mixer.music.pause()

    @staticmethod
    def resume() -> None:
        _mixer.music.unpause()

    @staticmethod
    def set_volume(volume: float) -> None:
        """Volume between 0.0 and 1.0."""
        _mixer.music.set_volume(max(0.0, min(1.0, volume)))

    @staticmethod
    def is_playing() -> bool:
        return _mixer.music.get_busy()

    @staticmethod
    def crossfade(path: str, fade_ms: int = 1000, loops: int = -1) -> None:
        """Fade out current track and fade in a new one."""
        _mixer.music.fadeout(fade_ms)
        _mixer.music.load(path)
        _mixer.music.play(loops=loops, fade_ms=fade_ms)


class SoundEffect:
    """Short fire-and-forget sounds. Multiple can play simultaneously."""

    def __init__(self, path: str) -> None:
        self._sound = _mixer.Sound(path)

    def play(self) -> None:
        self._sound.play()

    def set_volume(self, volume: float) -> None:
        self._sound.set_volume(max(0.0, min(1.0, volume)))
