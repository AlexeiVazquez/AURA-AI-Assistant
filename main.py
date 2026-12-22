import asyncio
import random
from config.settings import USER_NAME
from datetime import datetime
from core.command_router import process_command
from voice.speaker import Speaker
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


async def main():
    speaker = Speaker()

    print("Initializing AURA...")

    greeting = get_greeting(USER_NAME)
    await speaker.speak(greeting)

    while True:
        command = input(f"\n{USER_NAME}: ").strip()

        if not command:
            continue

        if command.lower() in (
            "salir",
            "adiós",
            "hasta mañana",
            "hasta luego"
        ):
            await speaker.speak(
                f"Hasta pronto, {USER_NAME}. "
                "Espero que tengas un bonito día."
            )
            break

        try:
            # Detect routines / Detectar rutinas
            routine = find_routine(command)

            if routine:
                await execute_routine(routine, speaker)
                continue

            # Individual commands / Comandos individuales
            response = await asyncio.to_thread(
                process_command, command
            )

            await speaker.speak(response)

        except Exception as error:
            print(f"[ERROR] {error}")




if __name__ == "__main__":
    asyncio.run(main())
