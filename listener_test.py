import time

from voice.microphone import Microphone
from voice.listener import Listener


def main():
    print("=" * 50)
    print("AURA - Speech Recognition Test")
    print("=" * 50)

    microphone = Microphone()
    listener = Listener()

    print("\nMicrophone ready.")
    print("Speech recognition ready.")

    while True:
        command = input(
            "\nPress ENTER to speak or type 'exit': "
        )

        if command.lower().strip() == "exit":
            break

        print("\nRecording starts in...")

        for number in range(3, 0, -1):
            print(number)
            time.sleep(1)

        print("Listening...")

        audio = microphone.record(duration=5)

        print("Processing audio...")

        start_time = time.perf_counter()

        text = listener.transcribe(audio)

        elapsed_time = time.perf_counter() - start_time

        print("\n" + "-" * 50)
        print(f"Recognized text: {text or '[No speech detected]'}")
        print(f"Processing time: {elapsed_time:.2f} seconds")
        print("-" * 50)

    print("\nSpeech recognition test completed.")


if __name__ == "__main__":
    main()
