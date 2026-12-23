import time
import numpy as np

from faster_whisper import WhisperModel


class Listener:
    """
    Local speech recognition module for AURA.
    Módulo de reconocimiento de voz local para AURA.
    """

    def __init__(
        self,
        model_size="small",
        device="cpu",
        compute_type="int8",
        language="es"
    ):
        self.model_size = model_size
        self.language = language

        print(f"Loading Whisper model: {model_size}...")

        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )

        print("Whisper model loaded successfully.")

    def transcribe(self, audio: np.ndarray) -> str:
        """Convert recorded audio into text."""

        if audio.size == 0:
            return ""

        start_time = time.perf_counter()

        segments, info = self.model.transcribe(
            audio,
            language=self.language,
            beam_size=1,
            vad_filter=True,
            condition_on_previous_text=False,
            initial_prompt=(
                "AURA es una asistente virtual. "
                "Los comandos se realizan en español."
            ),
            hotwords=(
                "AURA, ChatGPT, Claude, PyCharm, GitHub, "
                "Spotify, Discord, Steam, League of Legends, Opera"
            )
        )

        text = " ".join(
            segment.text.strip()
            for segment in segments
        )

        elapsed = time.perf_counter() - start_time

        print(f"[Whisper] Processing time: {elapsed:.2f}s")

        return text.strip()
