#!/usr/bin/env python3
"""
Sound effects module for hacker terminal
Generates computer beeps and typing sounds
"""

import random
import time
from typing import Optional

try:
    import pygame
    SOUND_AVAILABLE = True
except ImportError:
    SOUND_AVAILABLE = False


class SoundPlayer:
    """Handle sound effects"""

    def __init__(self, enabled: bool = True):
        self.enabled = enabled and SOUND_AVAILABLE

        if self.enabled:
            try:
                pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
                self.sounds = {}
                self._generate_sounds()
            except Exception as e:
                print(f"Warning: Could not initialize sound: {e}")
                self.enabled = False

    def _generate_sounds(self):
        """Generate simple beep sounds programmatically"""
        # We'll use simple sine waves for beeps
        # This is a placeholder - in production you'd use actual sound files
        pass

    def play_beep(self, frequency: int = 800, duration: float = 0.1):
        """Play a simple beep"""
        if not self.enabled:
            return

        try:
            # Generate a simple square wave beep
            sample_rate = 22050
            n_samples = int(round(duration * sample_rate))

            # Create a simple beep using pygame
            # For simplicity, we'll just play a notification
            # In production, use actual .wav files or generate with numpy
            pass
        except Exception:
            pass

    def play_typing(self):
        """Play typing sound"""
        if not self.enabled:
            return
        # Placeholder for typing sound
        pass

    def play_alert(self):
        """Play alert sound"""
        if not self.enabled:
            return
        self.play_beep(1000, 0.2)

    def play_error(self):
        """Play error sound"""
        if not self.enabled:
            return
        self.play_beep(400, 0.3)

    def play_success(self):
        """Play success sound"""
        if not self.enabled:
            return
        self.play_beep(1200, 0.1)
        time.sleep(0.05)
        self.play_beep(1400, 0.1)


class TerminalBeep:
    """Simple terminal beep using ANSI escape sequences"""

    @staticmethod
    def beep():
        """Terminal bell sound"""
        print('\a', end='', flush=True)

    @staticmethod
    def beep_sequence(count: int = 3, delay: float = 0.2):
        """Multiple beeps"""
        for _ in range(count):
            TerminalBeep.beep()
            time.sleep(delay)


# Sound effect utilities
def typing_effect_with_sound(console, text: str, delay: float = 0.05):
    """Print text with typing effect and sound"""
    sound = SoundPlayer()

    for char in text:
        console.print(char, end='')
        sound.play_typing()
        time.sleep(delay)

    console.print()  # New line
