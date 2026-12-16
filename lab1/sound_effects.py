import io
import wave
import numpy as np
import pygame


def _make_tone(freq_start, freq_end, duration, volume=0.25, sample_rate=22050):
    n_samples = int(sample_rate * duration)
    t = np.linspace(0.0, duration, n_samples, endpoint=False)
    freqs = np.linspace(freq_start, freq_end, n_samples)
    phase = 2.0 * np.pi * np.cumsum(freqs) / sample_rate
    envelope = np.linspace(1.0, 0.0, n_samples)
    samples = (np.sin(phase) * envelope * volume * 32767).astype(np.int16)

    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(samples.tobytes())
    buf.seek(0)
    return pygame.mixer.Sound(file=buf)


class SoundEffects:
    def __init__(self):
        self.enabled = False
        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init(frequency=22050, size=-16, channels=1)
            self.shoot = _make_tone(880, 320, 0.08, volume=0.2)
            self.hit = _make_tone(320, 90, 0.14, volume=0.25)
            self.game_over = _make_tone(400, 110, 0.45, volume=0.3)
            self.enabled = True
        except pygame.error:
            self.shoot = None
            self.hit = None
            self.game_over = None

    def play_shoot(self):
        if self.enabled:
            self.shoot.play()

    def play_hit(self):
        if self.enabled:
            self.hit.play()

    def play_game_over(self):
        if self.enabled:
            self.game_over.play()
