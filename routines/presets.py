import json
import shutil
from pathlib import Path

from config.settings import USER_NAME


BASE_DIR = Path(__file__).resolve().parent.parent

DEFAULT_FILE = BASE_DIR / "config" / "routines.default.json"
LOCAL_FILE = BASE_DIR / "config" / "routines.local.json"


def load_routines() -> dict:
    """Load personalized routines."""

    if not LOCAL_FILE.exists():
        shutil.copyfile(DEFAULT_FILE, LOCAL_FILE)

    try:
        with LOCAL_FILE.open("r", encoding="utf-8") as file:
            routines = json.load(file)

        if not isinstance(routines, dict):
            raise ValueError("Invalid routines configuration")

    except (OSError, ValueError) as error:
        print(f"[ROUTINES ERROR] {error}")
        print("[ROUTINES] Loading default configuration")

        with DEFAULT_FILE.open("r", encoding="utf-8") as file:
            routines = json.load(file)

    for routine in routines.values():
        routine["greeting"] = routine["greeting"].replace(
            "{user}", USER_NAME
        )

        routine["completion"] = routine["completion"].replace(
            "{user}", USER_NAME
        )

    return routines


ROUTINES = load_routines()
