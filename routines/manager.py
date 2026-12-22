import asyncio

from routines.presets import ROUTINES
from skills.applications import open_application
from skills.web import open_website


ACTION_HANDLERS = {
    "application": open_application,
    "website": open_website,
}


def find_routine(command: str):
    command = command.lower().strip().rstrip(".!?")

    if command.startswith("aura,"):
        command = command[5:].strip()

    elif command.startswith("aura "):
        command = command[5:].strip()

    for name, routine in ROUTINES.items():
        if command in routine["aliases"]:
            return name

    return None


async def execute_routine(routine_name: str, speaker):
    routine = ROUTINES.get(routine_name)

    if routine is None:
        await speaker.speak(
            "No encontré esa rutina."
        )
        return

    await speaker.speak(routine["greeting"])

    errors = []

    for action_type, target in routine["actions"]:
        try:
            handler = ACTION_HANDLERS[action_type]

            result = await asyncio.to_thread(
                handler, target
            )

            print(f"[ROUTINE] {target}: {result}")

            if not result.startswith("Claro, abriendo"):
                errors.append(target)

        except Exception as error:
            print(f"[ROUTINE ERROR] {error}")
            errors.append(target)

        await asyncio.sleep(1.5)

    if errors:
        failed = ", ".join(errors)

        await speaker.speak(
            f"Terminé la rutina, pero tuve problemas "
            f"para abrir: {failed}."
        )

    else:
        await speaker.speak(routine["completion"])
