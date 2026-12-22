import json
import os
import subprocess
from functools import lru_cache


# Basic Windows applications / Aplicaciones básicas
APPLICATIONS = {
    "calculadora": "calc.exe",
    "bloc de notas": "notepad.exe",
    "explorador": "explorer.exe",
    "administrador de tareas": "Taskmgr.exe",
    "paint": "mspaint.exe",
    "cmd": "cmd.exe",
    "powershell": "powershell.exe",
}


# Application aliases / Alias de aplicaciones
APP_ALIASES = {
    "opera": "Navegador Opera",
    "opera gx": "Navegador Opera",
    "pycharm": "PyCharm",
    "discord": "Discord",
    "spotify": "Spotify",
    "steam": "Steam",
    "riot": "Cliente de Riot",
    "riot client": "Cliente de Riot",
    "league of legends": "League of Legends",
    "lol": "League of Legends",
    "epic games": "Epic Games Launcher",
    "epic": "Epic Games Launcher",
    "battle.net": "Battle.net",
    "xbox": "Xbox",
    "visual studio code": "Visual Studio Code",
    "vscode": "Visual Studio Code",
}


@lru_cache(maxsize=1)
def get_installed_apps() -> dict:
    """Detect applications registered in Windows."""

    command = (
        "[Console]::OutputEncoding = "
        "[System.Text.Encoding]::UTF8; "
        "Get-StartApps | "
        "Select-Object Name, AppID | "
        "ConvertTo-Json -Compress"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
        timeout=20,
        creationflags=subprocess.CREATE_NO_WINDOW
    )

    apps = json.loads(result.stdout or "[]")

    if isinstance(apps, dict):
        apps = [apps]

    return {
        app["Name"].lower(): app["AppID"]
        for app in apps
    }


def find_application(app_name: str):
    target = APP_ALIASES.get(app_name, app_name).lower()

    installed_apps = get_installed_apps()

    # Exact match / Coincidencia exacta
    if target in installed_apps:
        return installed_apps[target]

    # Versioned applications / Aplicaciones con versión
    matches = [
        app_id
        for name, app_id in installed_apps.items()
        if name.startswith(target + " ")
    ]

    if len(matches) == 1:
        return matches[0]

    return None


def open_application(app_name: str) -> str:
    app_name = app_name.lower().strip()

    try:
        if app_name in APPLICATIONS:
            subprocess.Popen([APPLICATIONS[app_name]])
            return f"Claro, abriendo {app_name}."

        app_id = find_application(app_name)

        if not app_id:
            return (
                f"No encontré una aplicación única "
                f"llamada {app_name}."
            )

        os.startfile(f"shell:AppsFolder\\{app_id}")

        return f"Claro, abriendo {app_name}."

    except Exception as error:
        print(f"[APPLICATION ERROR] {error}")

        return (
            f"No pude abrir {app_name}. "
            "Revisemos su configuración."
        )
