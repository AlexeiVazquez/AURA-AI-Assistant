from voice.wake_word import WakeWord


def main():
    wake_word = WakeWord()

    tests = [
        "AURA, quiero programar.",
        "Aura abre Spotify.",
        "Hola, AURA.",
        "Oye AURA, abre Discord.",
        "Hey AURA, quiero jugar.",
        "Ahora quiero programar.",
        "Hoy quiero estudiar.",
        "La palabra aura tiene varios significados.",
        "AURA",
        "Aurora abre Steam."
    ]

    print("=" * 50)
    print("AURA - Wake Word Test")
    print("=" * 50)

    for text in tests:
        detected = wake_word.detect(text)
        command = wake_word.extract_command(text)

        print(f"\nInput: {text}")
        print(f"Activated: {detected}")
        print(f"Command: {command or '[None]'}")


if __name__ == "__main__":
    main()
