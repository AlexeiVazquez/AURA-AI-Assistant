import asyncio
import time
from config.settings import USER_NAME
from voice.microphone import Microphone
from voice.listener import Listener
from voice.wake_word import WakeWord


class VoiceController:
    """
    Voice interaction controller for AURA.
    Controlador de interacción por voz para AURA.
    """

    def __init__(self, speaker):
        self.speaker = speaker
        self.microphone = Microphone()
        self.listener = Listener()
        self.wake_word = WakeWord()

        self.active = False

    async def listen(self) -> str:
        """Capture and transcribe audio dynamically."""

        print("[AURA] Listening...")

        audio = await asyncio.to_thread(
            self.microphone.record_until_silence
        )

        if audio.size == 0:
            return ""

        print("[AURA] Processing audio...")

        text = await asyncio.to_thread(
            self.listener.transcribe,
            audio
        )

        if text:
            print(f"[Recognized] {text}")

        return text.strip()

    async def get_command(self) -> str:
        """Wait for a voice command."""

        activation_deadline = 0

        while True:
            text = await self.listen()

            # Activation timeout / Tiempo de activación
            if self.active and time.monotonic() >= activation_deadline:
                self.active = False
                print("[AURA] Activation expired.")

            # Ignore silence / Ignorar silencios
            if not text:
                continue

            # Follow-up command / Comando de seguimiento
            if self.active:
                if self.wake_word.detect(text):
                    command = self.wake_word.extract_command(text)

                    if not command:
                        activation_deadline = time.monotonic() + 20
                        continue
                else:
                    command = text

                self.active = False
                return command

            # Wake word detection / Detección de activación
            if not self.wake_word.detect(text):
                continue

            command = self.wake_word.extract_command(text)

            if command:
                return command

            await self.speaker.speak(
                f"Aquí estoy, {USER_NAME}. ¿Qué necesitas?"
            )

            await asyncio.sleep(0.05)

            self.active = True
            activation_deadline = time.monotonic() + 20

            print("[AURA] Waiting for your command...")
