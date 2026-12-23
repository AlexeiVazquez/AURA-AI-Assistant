import time
import sounddevice as sd

from voice.microphone import Microphone


def main():
    microphone = Microphone()

    print("=" * 50)
    print("AURA - Microphone Test")
    print("=" * 50)

    device = microphone.get_device_info()

    print(f"Microphone: {device['name']}")
    print(f"Sample rate: {microphone.sample_rate} Hz")
    print(f"Channels: {microphone.channels}")

    print("\nRecording starts in...")

    for number in range(3, 0, -1):
        print(number)
        time.sleep(1)

    print("\nRecording... Speak now!")

    audio = microphone.record(duration=5)

    print("\nRecording completed.")
    print(f"Audio samples: {len(audio)}")
    print(f"Audio level: {microphone.get_audio_level(audio):.6f}")

    print("\nPlaying recorded audio...")

    sd.play(audio, microphone.sample_rate)
    sd.wait()

    print("\nMicrophone test completed.")


if __name__ == "__main__":
    main()
