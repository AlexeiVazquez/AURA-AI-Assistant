from skills.applications import (
    APPLICATIONS,
    APP_ALIASES,
    open_application
)
from skills.web import WEBSITES, open_website
from skills.system import (
    get_system_status,
    get_cpu_status,
    get_ram_status,
    get_gpu_status
)

def process_command(command: str) -> str:
    command = command.lower().strip().rstrip(".!?")

    if command.startswith("aura,"):
        command = command[5:].strip()

    elif command.startswith("aura "):
        command = command[5:].strip()

    if command in (
        "cómo está mi computadora",
        "como esta mi computadora",
        "estado del sistema",
        "rendimiento"
    ):
        return get_system_status()
    # GPU monitoring / Monitoreo de GPU
    if command in (
        "estado de la gráfica",
        "estado de la grafica",
        "estado de la gpu",
        "estado de la tarjeta de video",
        "estado de la tarjeta gráfica",
        "gpu"
    ):
        return get_gpu_status()

    # CPU monitoring / Monitoreo de CPU
    if command in (
        "estado del procesador",
        "estado de la cpu",
        "cpu"
    ):
        return get_cpu_status()

    # RAM monitoring / Monitoreo de RAM
    if command in (
        "estado de la memoria",
        "estado de la ram",
        "memoria ram",
        "ram"
    ):
        return get_ram_status()

    if command.startswith("abre "):
        target = command[5:].strip()

        if target in APPLICATIONS or target in APP_ALIASES:
            return open_application(target)

        if target in WEBSITES:
            return open_website(target)

        return open_application(target)

    if command in ("hola", "hola aura"):
        return "Hola. Qué gusto hablar contigo."

    return (
        "Todavía no sé cómo realizar esa acción, "
        "pero estoy aprendiendo."
    )
