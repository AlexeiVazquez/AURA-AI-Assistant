import asyncio
import random

from datetime import datetime
from config.settings import USER_NAME
from core.command_router import process_command
from voice.speaker import Speaker
from voice.voice_controller import VoiceController
from routines.manager import find_routine, execute_routine


def get_greeting(name: str) -> str:
    hour = datetime.now().hour

    if 5 <= hour < 12:
        greetings = [
            f"Buenos días, {name}. Espero que hayas descansado bien.",
            f"Hola, {name}. Un nuevo día nos espera.",
            f"Buenos días, {name}. Qué gusto comenzar el día contigo."
        ]

    elif 12 <= hour < 19:
        greetings = [
            f"Buenas tardes, {name}. Qué gusto tenerte de vuelta.",
            f"Hola, {name}. Espero que estés teniendo un bonito día.",
            f"Buenas tardes, {name}. Estoy lista para ayudarte."
        ]

    elif 19 <= hour < 24:
        greetings = [
            f"Buenas noches, {name}. Espero que hayas tenido un buen día.",
            f"Hola, {name}. Qué gusto volver a escucharte.",
            f"Buenas noches, {name}. ¿Qué hacemos hoy?"
        ]

    else:
        greetings = [
            f"Hola, {name}. Veo que seguimos despiertos.",
            f"Hola, {name}. Es un poco tarde, pero estoy lista para ayudarte.",
            f"Qué gusto tenerte aquí, {name}. ¿En qué trabajaremos esta madrugada?"
        ]

    return random.choice(greetings)


async def execute_command(command, speaker):
    """
    Execute commands from any input mode.
    Ejecutar comandos desde cualquier modo de entrada.
    """

    routine = find_routine(command)

    if routine:
        await execute_routine(routine, speaker)
        return

    response = await asyncio.to_thread(
        process_command,
        command
    )

    await speaker.speak(response)


async def main():
    speaker = Speaker()
    voice_controller = None
    mode = "keyboard"

    print("=" * 50)
    print("AURA - Adaptive User Routine Assistant")
    print("=" * 50)

    print("Initializing AURA...")

    greeting = get_greeting(USER_NAME)
    await speaker.speak(greeting)

    print("\nAvailable modes / Modos disponibles:")
    print("1. Keyboard / Teclado")
    print("2. Voice / Voz")
    print("\nCommands: modo voz, modo teclado, salir")

    while True:
        try:
            # Input selection / Selección de entrada
            if mode == "keyboard":
                command = await asyncio.to_thread(
                    input,
                    f"\n{USER_NAME}: "
                )

            else:
                command = await voice_controller.get_command()

            command = command.strip()

            if not command:
                continue

            normalized = command.lower().rstrip(".!?").strip()

            # Exit / Salir
            if normalized in (
                "salir",
                "adiós",
                "adios",
                "hasta mañana",
                "hasta luego"
            ):
                await speaker.speak(
                    f"Hasta pronto, {USER_NAME}. "
                    "Espero que tengas un bonito día."
                )
                break

            # Voice mode / Modo voz
            if normalized in ("modo voz", "2"):
                if mode == "voice":
                    await speaker.speak(
                        "El modo de voz ya está activado."
                    )
                    continue

                if voice_controller is None:
                    print("[AURA] Loading voice recognition...")

                    voice_controller = await asyncio.to_thread(
                        VoiceController,
                        speaker
                    )

                await speaker.speak(
                    f"Modo de voz activado, {USER_NAME}. "
                    "Puedes llamarme cuando me necesites."
                )

                mode = "voice"

                await asyncio.sleep(0.3)
                continue

            # Keyboard mode / Modo teclado
            if normalized in ("modo teclado", "1"):
                mode = "keyboard"

                await speaker.speak(
                    f"Modo teclado activado, {USER_NAME}."
                )

                continue

            # Execute instruction / Ejecutar instrucción
            await execute_command(normalized, speaker)

            await asyncio.sleep(0.05)

        except Exception as error:
            print(f"[ERROR] {error}")

            if mode == "voice":
                mode = "keyboard"
                print("[AURA] Returning to keyboard mode.")


if __name__ == "__main__":
    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\n[AURA] Assistant stopped.")
