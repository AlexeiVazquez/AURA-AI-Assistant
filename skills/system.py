import json
import subprocess
from functools import lru_cache

import psutil


def run_powershell(command: str):
    """Execute a PowerShell query and return JSON data."""

    result = subprocess.run(
        [
            "powershell.exe",
            "-NoProfile",
            "-Command",
            "[Console]::OutputEncoding = "
            "[System.Text.Encoding]::UTF8; "
            + command
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=20,
        check=True,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

    return json.loads(result.stdout.strip() or "null")


@lru_cache(maxsize=1)
def get_gpu_name() -> str:
    """Detect the installed graphics adapters."""

    try:
        data = run_powershell(
            "Get-CimInstance Win32_VideoController | "
            "Select-Object -ExpandProperty Name | "
            "ConvertTo-Json -Compress"
        )

        if isinstance(data, list):
            return ", ".join(data)

        return data or "GPU desconocida"

    except Exception as error:
        print(f"[GPU ERROR] {error}")
        return "GPU desconocida"


def get_gpu_usage():
    """Estimate GPU usage using Windows GPU engines."""

    try:
        data = run_powershell(
            r"Get-Counter '\GPU Engine(*)\Utilization Percentage' | "
            "Select-Object -ExpandProperty CounterSamples | "
            "Select-Object InstanceName, CookedValue | "
            "ConvertTo-Json -Compress"
        )

        if data is None:
            return None

        if isinstance(data, dict):
            data = [data]

        engines = {}

        for item in data:
            name = item["InstanceName"]
            value = max(0.0, float(item["CookedValue"]))

            if "_luid_" not in name:
                continue

            engine = name.split("_luid_", 1)[1]

            engines[engine] = (
                engines.get(engine, 0.0) + value
            )

        if not engines:
            return None

        return min(100.0, max(engines.values()))

    except Exception as error:
        print(f"[GPU ERROR] {error}")
        return None


def get_gpu_memory():
    """Get dedicated GPU memory usage in gigabytes."""

    try:
        data = run_powershell(
            r"Get-Counter '\GPU Adapter Memory(*)\Dedicated Usage' | "
            "Select-Object -ExpandProperty CounterSamples | "
            "Select-Object InstanceName, CookedValue | "
            "ConvertTo-Json -Compress"
        )

        if data is None:
            return None

        if isinstance(data, dict):
            data = [data]

        values = [
            float(item["CookedValue"])
            for item in data
            if item["InstanceName"].lower() != "_total"
        ]

        if not values:
            return None

        return sum(values) / (1024 ** 3)

    except Exception as error:
        print(f"[VRAM ERROR] {error}")
        return None


def get_cpu_status() -> str:
    cpu = psutil.cpu_percent(interval=1)

    return (
        f"El procesador está trabajando "
        f"al {cpu:.1f} por ciento."
    )


def get_ram_status() -> str:
    memory = psutil.virtual_memory()

    total = memory.total / (1024 ** 3)
    used = (memory.total - memory.available) / (1024 ** 3)

    return (
        f"La memoria RAM está al "
        f"{memory.percent:.1f} por ciento, "
        f"con {used:.1f} gigabytes utilizados "
        f"de {total:.1f} en total."
    )


def get_gpu_status() -> str:
    name = get_gpu_name()
    usage = get_gpu_usage()
    memory = get_gpu_memory()

    response = f"Tu tarjeta gráfica detectada es {name}. "

    if usage is not None:
        response += (
            f"La utilización gráfica es aproximadamente "
            f"del {usage:.1f} por ciento. "
        )
    else:
        response += (
            "No pude consultar su utilización. "
        )

    if memory is not None:
        response += (
            f"Actualmente se utilizan "
            f"{memory:.2f} gigabytes "
            f"de memoria gráfica dedicada."
        )
    else:
        response += (
            "No pude consultar la memoria gráfica."
        )

    return response


def get_system_status() -> str:
    return (
        f"{get_cpu_status()} "
        f"{get_ram_status()} "
        f"{get_gpu_status()}"
    )
