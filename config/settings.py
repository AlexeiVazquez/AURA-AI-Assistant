import os

# Assistant configuration / Configuración del asistente
ASSISTANT_NAME = "AURA"
VERSION = "0.1.0"

# User configuration / Configuración del usuario
USER_NAME = os.getenv("AURA_USER_NAME", "Usuario")

# Voice configuration / Configuración de voz
VOICE = "es-CO-SalomeNeural"
VOICE_RATE = "-1%"
VOICE_PITCH = "+4Hz"
VOICE_VOLUME = "+0%"
