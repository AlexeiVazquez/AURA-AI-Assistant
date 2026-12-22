import asyncio
import edge_tts
import pygame
import tempfile
import os

VOICES = {
    "1": ("Dalia - México", "es-MX-DaliaNeural"),
    "2": ("Salome - Colombia", "es-CO-SalomeNeural"),
    "3": ("Elvira - España", "es-ES-ElviraNeural"),
    "4": ("Sofia - Argentina", "es-AR-ElenaNeural"),
    "5": ("Catalina - Chile", "es-CL-CatalinaNeural"),
    "6": ("Sonia - Inglés británico", "en-GB-SoniaNeural"),
    "7": ("Jenny - Inglés americano", "en-US-JennyNeural"),
    "8": ("Aria - Inglés americano", "en-US-AriaNeural"),
}


SPANISH_TEXT = (
    "Hola, Alexei. Qué gusto tenerte de vuelta. "
    "Todo está listo para comenzar. "
    "Espero que tengas un excelente día. "
    "Recuerda que no tienes que hacerlo todo de una vez. "
    "Vamos paso a paso. "
    "Dime, ¿qué hacemos hoy?"
)


ENGLISH_TEXT = (
    "Hello, Alexei. It's lovely to have you back. "
    "Everything is ready. "
    "I hope you're having a wonderful day. "
    "Take your time. "
    "What shall we do today?"
)


async def speak(text, voice):
    fd, filename = tempfile.mkstemp(suffix=".mp3")
    os.close(fd)

    try:
        communicate = edge_tts.Communicate(
            text=text,
            voice=voice,
            rate="-10%",
            pitch="+4Hz",
            volume="+0%"
        )

        await communicate.save(filename)

        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

    finally:
        pygame.mixer.music.unload()
        if os.path.exists(filename):
            os.remove(filename)


async def main():
    pygame.mixer.init()

    try:
        while True:
            print("\n=== JARVIS VOICE LAB ===")

            for key, (name, _) in VOICES.items():
                print(f"{key}. {name}")

            print("0. Salir")

            option = input("\nSelecciona una voz: ")

            if option == "0":
                break

            if option not in VOICES:
                print("Opción inválida.")
                continue

            name, voice = VOICES[option]
            print(f"\nProbando voz: {name}")

            text = (
                ENGLISH_TEXT
                if voice.startswith("en-")
                else SPANISH_TEXT
            )

            try:
                await speak(text, voice)
            except Exception as error:
                print(f"Error de voz: {error}")

    finally:
        pygame.mixer.quit()


if __name__ == "__main__":
    asyncio.run(main())
