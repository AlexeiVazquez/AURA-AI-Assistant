import sounddevice as sd
import numpy as np
import time

from collections import deque


class Microphone:
    """
    Audio capture module for AURA.
    Módulo de captura de audio para AURA.
    """

    def __init__(self, device=None, sample_rate=16000):
        self.device = device
        self.sample_rate = sample_rate
        self.channels = 1

    def get_device_info(self):
        """Get input device information."""
        return sd.query_devices(self.device, kind="input")

    def record(self, duration=5):
        """Record audio for a fixed duration."""

        sd.check_input_settings(
            device=self.device,
            channels=self.channels,
            dtype="float32",
            samplerate=self.sample_rate
        )

        audio = sd.rec(
            frames=int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=self.channels,
            dtype="float32",
            device=self.device
        )

        sd.wait()

        return audio.flatten()

    def get_audio_level(self, audio):
        """Calculate the RMS audio level."""

        return float(np.sqrt(np.mean(np.square(audio))))

    def record_until_silence(
        self,
        threshold=0.008,
        silence_duration=0.7,
        max_duration=15,
        wait_timeout=5,
        pre_roll_duration=0.4
    ):
        """
        Record speech dynamically using audio activity.
        Grabar voz dinámicamente mediante actividad de audio.
        """

        block_duration = 0.03

        block_size = int(
            self.sample_rate * block_duration
        )

        pre_roll = deque(
            maxlen=max(
                1,
                round(pre_roll_duration / block_duration)
            )
        )

        frames = []

        speech_started = False
        silent_blocks = 0

        required_silent_blocks = round(
            silence_duration / block_duration
        )

        speech_start_time = None

        with sd.InputStream(
            samplerate=self.sample_rate,
            blocksize=block_size,
            device=self.device,
            channels=self.channels,
            dtype="float32"
        ) as stream:

            print("[Microphone] Ready.")

            start_time = time.monotonic()

            while True:

                data, overflowed = stream.read(block_size)

                if overflowed:
                    print("[Microphone] Audio overflow.")

                block = data.flatten().copy()

                level = self.get_audio_level(block)

                if not speech_started:

                    pre_roll.append(block)

                    if level >= threshold:

                        speech_started = True
                        speech_start_time = time.monotonic()

                        frames.extend(pre_roll)

                        print("[Microphone] Speech detected.")

                    elif time.monotonic() - start_time >= wait_timeout:

                        return np.array([], dtype=np.float32)

                else:

                    frames.append(block)

                    if level < threshold:
                        silent_blocks += 1
                    else:
                        silent_blocks = 0

                    if silent_blocks >= required_silent_blocks:

                        print("[Microphone] End of speech.")

                        break

                    if time.monotonic() - speech_start_time >= max_duration:

                        print("[Microphone] Maximum duration reached.")

                        break

        if not frames:
            return np.array([], dtype=np.float32)

        return np.concatenate(frames)
