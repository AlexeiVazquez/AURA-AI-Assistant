import asyncio
import os
import tempfile

import edge_tts
import pygame
from config.settings import (
    VOICE,
    VOICE_RATE,
    VOICE_PITCH,
    VOICE_VOLUME
)

class Speaker:
    def __init__(self):
        self.voice = VOICE
        self.rate = VOICE_RATE
        self.pitch = VOICE_PITCH
        self.volume = VOICE_VOLUME

    async def speak(self, text: str):
        print(f"Assistant: {text}")

        fd, filename = tempfile.mkstemp(suffix=".mp3")
        os.close(fd)

        try:
            communicate = edge_tts.Communicate(
                text=text,
                voice=self.voice,
                rate=self.rate,
                pitch=self.pitch,
                volume=self.volume
            )

            await communicate.save(filename)

            pygame.mixer.init()
            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                await asyncio.sleep(0.1)

        finally:
            if pygame.mixer.get_init():
                pygame.mixer.music.unload()
                pygame.mixer.quit()

            if os.path.exists(filename):
                os.remove(filename)
