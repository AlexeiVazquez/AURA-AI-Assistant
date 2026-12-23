
# AURA — Adaptive User Routine Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Version](https://img.shields.io/badge/Version-0.3.0-purple)
![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![License](https://img.shields.io/badge/License-MIT-green)

[Español](README.es.md) | English

## About the project

AURA is a personal desktop assistant designed to combine
artificial intelligence, voice interaction, task automation,
personalized routines, and data analytics.

The project aims to create an intelligent, modular,
and customizable assistant that improves everyday
productivity and provides a natural user experience.

AURA is inspired by fictional intelligent assistants
and developed as a real-world personal assistant for Windows.

## Current features

### Voice and personalization

- Neural text-to-speech using Edge TTS.
- Natural and customizable female voice.
- Dynamic greetings based on the time of day.
- Personalized user configuration.
- Continuous text-based interaction.
- Spoken responses in Spanish.
- Local speech recognition using Faster Whisper.
- Wake word detection using the name AURA.
- Dynamic microphone audio capture.
- Automatic speech and silence detection.
- Audio pre-roll buffer to reduce clipped speech.
- Follow-up conversation window.
- Switching between keyboard and voice interaction.
- Optimized audio capture and recognition latency.

### Windows automation

- Launch Windows applications.
- Automatically discover installed applications.
- Recognize application aliases.
- Open websites using the default browser.
- Handle unsupported commands and application errors.
- Execute supported commands through voice interaction.

### Personalized routines

- Gaming mode.
- Programming mode.
- Study mode.
- Customizable routines using JSON configuration files.
- Automatic creation of local user configuration.
- Sequential execution of multiple applications and websites.
- Voice-controlled routine activation.

### System monitoring

- CPU utilization.
- RAM utilization and available capacity.
- Automatic GPU model detection.
- Estimated GPU utilization.
- Dedicated GPU memory usage (VRAM).
- Voice-based system status requests.

## Interaction modes

AURA supports two interaction modes.

| Mode | Description |
|---|---|
| Keyboard | Enter commands directly through the terminal |
| Voice | Interact naturally using a microphone |

### Keyboard mode

Enter commands directly into the terminal.

Examples:

- Abre Spotify
- Quiero programar
- Estado del sistema

### Voice mode

Activate voice interaction by entering:

```text
modo voz
```

Once voice mode is active, use the wake word AURA
followed by a supported command.

Examples:

```text
AURA, abre Spotify.
AURA, quiero programar.
AURA, estado del sistema.
```

Users can also activate AURA before providing a command.

Example conversation:

```text
User: Hola, AURA.

AURA: Aquí estoy. ¿Qué necesitas?

User: Quiero programar.
```

The conversation window allows follow-up commands
without immediately repeating the wake word.

AURA waits for speech and uses silence detection
to determine when the user has finished speaking.

## Available commands

AURA currently accepts keyboard and voice commands
in Spanish.

| Command | Action |
|---|---|
| Abre calculadora | Launch Calculator |
| Abre Discord | Launch Discord |
| Abre Spotify | Launch Spotify |
| Abre Steam | Launch Steam |
| Abre PyCharm | Launch PyCharm |
| Abre LoL | Launch League of Legends |
| Abre YouTube | Open YouTube |
| Abre GitHub | Open GitHub |
| Abre ChatGPT | Open ChatGPT |
| Estado del sistema | System performance summary |
| Estado del procesador | CPU utilization |
| Estado de la memoria | RAM utilization |
| Estado de la gráfica | GPU and VRAM information |
| Quiero jugar | Activate gaming mode |
| Quiero programar | Activate programming mode |
| Quiero estudiar | Activate study mode |
| Modo voz | Enable voice interaction |
| Modo teclado | Return to keyboard interaction |
| Salir | Close AURA |

Application availability depends on the software
installed on the user's computer.

## Personalized routines

AURA includes three predefined routines.

| Routine | Applications and websites |
|---|---|
| Gaming | Discord, Spotify, League of Legends |
| Programming | PyCharm, GitHub, Claude, ChatGPT |
| Study | Coursera, ChatGPT |

Default routines are stored in:

```text
config/routines.default.json
```

On the first execution, AURA automatically creates:

```text
config/routines.local.json
```

Users can modify their local configuration without
changing the Python source code.

The local configuration is excluded from Git to
protect personal preferences.

Restart AURA after modifying the configuration.

## Speech recognition

AURA uses Faster Whisper for local speech recognition.

The current implementation uses the following configuration:

| Parameter | Value |
|---|---|
| Speech recognition engine | Faster Whisper |
| Model | Small |
| Processing device | CPU |
| Compute type | INT8 |
| Recognition language | Spanish |
| Audio sample rate | 16000 Hz |
| Audio channels | Mono |
| Wake word | AURA |

The speech recognition model may be downloaded
automatically during its first initialization.

After the model is available locally, speech
recognition does not require an internet connection.

The current implementation uses CPU inference
to provide compatibility across different
Windows hardware configurations.

## Privacy and data protection

AURA is designed with local processing and
personal configuration in mind.

- Microphone audio is processed locally for speech recognition.
- Local speech recognition does not require a cloud transcription API.
- Personal routine configuration is excluded from Git.
- Environment variables and local configuration files are excluded from Git.
- Local recordings, databases, logs, and AI models are excluded from Git.
- Neural voice synthesis uses Edge TTS and requires an internet connection.
- Text submitted for neural voice synthesis is processed by an external service.

AURA is not currently a fully offline assistant.

## Project architecture

```text
AURA/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── routines.default.json
├── core/
│   ├── __init__.py
│   └── command_router.py
├── routines/
│   ├── __init__.py
│   ├── manager.py
│   └── presets.py
├── skills/
│   ├── __init__.py
│   ├── applications.py
│   ├── system.py
│   └── web.py
├── voice/
│   ├── __init__.py
│   ├── listener.py
│   ├── microphone.py
│   ├── speaker.py
│   ├── voice_controller.py
│   └── wake_word.py
├── .gitignore
├── LICENSE
├── listener_test.py
├── main.py
├── microphone_test.py
├── README.md
├── README.es.md
├── requirements.txt
├── voice_test.py
└── wake_word_test.py
```

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| Edge TTS | Neural voice synthesis |
| Pygame | Audio playback |
| Faster Whisper | Local speech recognition |
| CTranslate2 | Optimized model inference |
| SoundDevice | Microphone audio capture |
| NumPy | Audio processing |
| Psutil | System performance monitoring |
| PowerShell | Windows integration and GPU monitoring |
| JSON | Personalized routine configuration |
| Git | Version control |
| GitHub | Source code hosting and documentation |

## Installation

### 1. Clone the repository

```powershell
git clone https://github.com/AlexeiVazquez/AURA-AI-Assistant.git
cd AURA-AI-Assistant
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 5. Configure your name

For the current session:

```powershell
$env:AURA_USER_NAME = "Your name"
```

For permanent user configuration:

```powershell
[Environment]::SetEnvironmentVariable("AURA_USER_NAME", "Your name", "User")
```

Restart your terminal to load the permanent configuration.

### 6. Run AURA

```powershell
python main.py
```

### 7. Enable voice interaction

Enter the following command:

```text
modo voz
```

Wait for the speech recognition model to initialize
before interacting with AURA.

## Testing

AURA includes independent testing scripts for
its voice interaction components.

### Neural voice synthesis

```powershell
python voice_test.py
```

### Microphone capture

```powershell
python microphone_test.py
```

### Speech recognition

```powershell
python listener_test.py
```

### Wake word detection

```powershell
python wake_word_test.py
```

### Dependency validation

```powershell
python -m pip check
```

## Requirements

- Windows 10 or Windows 11.
- Python 3.12.
- Internet connection for neural voice synthesis.
- Internet connection for the initial speech model download.
- Audio output device.
- Compatible microphone for voice interaction.
- Sufficient RAM and storage for the speech recognition model.
- PowerShell.
- Compatible Windows GPU performance counters for GPU monitoring.

## Current limitations

- Commands are currently processed through predefined rules.
- Large language model integration is planned.
- Speech recognition is currently optimized for Spanish.
- Recognition accuracy depends on pronunciation, microphone quality,
  and environmental noise.
- Similar-sounding words may occasionally be misrecognized.
- Speech recognition latency depends on available hardware.
- Wake word detection relies on speech transcription.
- Simultaneous speech interruption during voice playback
  is not currently supported.
- GPU monitoring depends on Windows performance counters.
- GPU utilization is an estimate based on graphics engines.
- GPU temperature and total VRAM detection are not implemented.
- Application detection is limited to supported Windows applications
  and applications registered in the Start menu.
- Neural voice synthesis requires an internet connection.

## Development roadmap

| Version | Milestone | Status |
|---|---|---|
| v0.1.0 | Initial architecture and neural voice | Completed |
| v0.2.0 | First Actions — Automation and routines | Completed |
| v0.3.0 | Listening — Voice recognition | Completed |
| v0.4.0 | Intelligence — AI integration | Planned |
| v0.5.0 | Memory — Persistent user context | Planned |
| v0.6.0 | Awakening — Automatic startup | Planned |
| v0.7.0 | Analytics — Data collection and analysis | Planned |
| v0.8.0 | Interface — Desktop graphical interface | Planned |
| v0.9.0 | Proactive — Intelligent assistance | Planned |
| v1.0.0 | First stable release | Planned |

## Project status

**Version 0.3.0 — Listening**

AURA is currently under active development as a
personal learning and professional portfolio project
focused on artificial intelligence, automation,
software development, and data analytics.

The third development milestone introduces local
speech recognition, wake word activation, dynamic
audio capture, and natural voice-based interaction.

The project follows an incremental development approach,
with new features introduced through independent
development milestones.

## Author

**Alexei Bladimir Vázquez Murrieta**

GitHub: [AlexeiVazquez](https://github.com/AlexeiVazquez)

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.
