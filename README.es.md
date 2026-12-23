
# AURA — Adaptive User Routine Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Plataforma](https://img.shields.io/badge/Plataforma-Windows-blue)
![Versión](https://img.shields.io/badge/Versión-0.3.0-purple)
![Estado](https://img.shields.io/badge/Estado-En%20desarrollo-orange)
![Licencia](https://img.shields.io/badge/Licencia-MIT-green)

Español | [English](README.md)

## Acerca del proyecto

AURA es una asistente personal de escritorio diseñada
para combinar inteligencia artificial, interacción por voz,
automatización de tareas, rutinas personalizadas y análisis
de datos.

El proyecto busca desarrollar una asistente inteligente,
modular y personalizable que facilite las actividades
cotidianas y proporcione una experiencia de usuario natural.

AURA está inspirada en asistentes inteligentes de ficción
y busca trasladar este concepto a una asistente personal
funcional para Windows.

## Funcionalidades actuales

### Voz y personalización

- Síntesis de voz neuronal mediante Edge TTS.
- Voz femenina natural y personalizable.
- Saludos dinámicos según la hora del día.
- Configuración personalizada del usuario.
- Interacción continua mediante comandos de texto.
- Respuestas habladas en español.
- Reconocimiento de voz local mediante Faster Whisper.
- Detección de la palabra de activación AURA.
- Captura dinámica de audio mediante micrófono.
- Detección automática de voz y silencio.
- Búfer previo de audio para reducir cortes al inicio de las frases.
- Ventana de conversación para comandos consecutivos.
- Alternancia entre interacción por teclado y voz.
- Optimización de la latencia de captura y reconocimiento.

### Automatización de Windows

- Apertura de aplicaciones de Windows.
- Detección automática de aplicaciones instaladas.
- Reconocimiento de alias de aplicaciones.
- Apertura de sitios web mediante el navegador predeterminado.
- Manejo de comandos no reconocidos y errores de aplicaciones.
- Ejecución de comandos compatibles mediante instrucciones de voz.

### Rutinas personalizadas

- Modo gaming.
- Modo programación.
- Modo estudio.
- Rutinas personalizables mediante archivos JSON.
- Generación automática de la configuración local.
- Ejecución secuencial de aplicaciones y sitios web.
- Activación de rutinas mediante comandos de voz.

### Monitoreo del sistema

- Porcentaje de utilización del procesador (CPU).
- Utilización y capacidad disponible de memoria RAM.
- Detección automática del modelo de tarjeta gráfica.
- Porcentaje estimado de utilización de la GPU.
- Uso de memoria gráfica dedicada (VRAM).
- Consultas del estado del sistema mediante comandos de voz.

## Modos de interacción

AURA dispone de dos modos de interacción.

| Modo | Descripción |
|---|---|
| Teclado | Introducción de comandos directamente desde la terminal |
| Voz | Interacción natural mediante un micrófono |

### Modo teclado

Introduce los comandos directamente en la terminal.

Ejemplos:

- Abre Spotify
- Quiero programar
- Estado del sistema

### Modo voz

Activa la interacción por voz introduciendo:

```text
modo voz
```

Una vez activado el modo voz, utiliza la palabra de
activación AURA seguida de un comando compatible.

Ejemplos:

```text
AURA, abre Spotify.
AURA, quiero programar.
AURA, estado del sistema.
```

También es posible llamar a AURA antes de proporcionar
una instrucción.

Ejemplo de conversación:

```text
Usuario: Hola, AURA.

AURA: Aquí estoy. ¿Qué necesitas?

Usuario: Quiero programar.
```

La ventana de conversación permite realizar comandos
consecutivos sin repetir inmediatamente la palabra
de activación.

AURA espera a que el usuario comience a hablar y utiliza
la detección de silencio para determinar cuándo ha
terminado de hablar.

## Comandos disponibles

Actualmente, AURA acepta comandos de teclado y voz
en español.

| Comando | Acción |
|---|---|
| Abre calculadora | Abrir calculadora |
| Abre Discord | Abrir Discord |
| Abre Spotify | Abrir Spotify |
| Abre Steam | Abrir Steam |
| Abre PyCharm | Abrir PyCharm |
| Abre LoL | Abrir League of Legends |
| Abre YouTube | Abrir YouTube |
| Abre GitHub | Abrir GitHub |
| Abre ChatGPT | Abrir ChatGPT |
| Estado del sistema | Resumen del rendimiento |
| Estado del procesador | Consultar utilización de CPU |
| Estado de la memoria | Consultar utilización de RAM |
| Estado de la gráfica | Consultar GPU y VRAM |
| Quiero jugar | Activar modo gaming |
| Quiero programar | Activar modo programación |
| Quiero estudiar | Activar modo estudio |
| Modo voz | Activar interacción por voz |
| Modo teclado | Regresar a la interacción por teclado |
| Salir | Cerrar AURA |

La disponibilidad de las aplicaciones depende del
software instalado en la computadora del usuario.

## Rutinas personalizadas

AURA incluye tres rutinas predefinidas.

| Rutina | Aplicaciones y sitios web |
|---|---|
| Gaming | Discord, Spotify, League of Legends |
| Programación | PyCharm, GitHub, Claude, ChatGPT |
| Estudio | Coursera, ChatGPT |

Las rutinas predeterminadas se almacenan en:

```text
config/routines.default.json
```

Durante la primera ejecución, AURA genera automáticamente:

```text
config/routines.local.json
```

El usuario puede modificar su configuración local sin
necesidad de cambiar el código fuente de Python.

La configuración local se excluye de Git para proteger
las preferencias personales del usuario.

Es necesario reiniciar AURA después de modificar
la configuración.

## Reconocimiento de voz

AURA utiliza Faster Whisper para realizar el
reconocimiento de voz de manera local.

La implementación actual utiliza la siguiente
configuración:

| Parámetro | Valor |
|---|---|
| Motor de reconocimiento | Faster Whisper |
| Modelo | Small |
| Dispositivo de procesamiento | CPU |
| Tipo de cómputo | INT8 |
| Idioma de reconocimiento | Español |
| Frecuencia de muestreo | 16000 Hz |
| Canales de audio | Mono |
| Palabra de activación | AURA |

El modelo de reconocimiento de voz puede descargarse
automáticamente durante su primera inicialización.

Una vez que el modelo está disponible localmente,
el reconocimiento de voz no requiere conexión a internet.

La implementación actual utiliza inferencia mediante
CPU para proporcionar compatibilidad con diferentes
configuraciones de hardware en Windows.

## Privacidad y protección de datos

AURA está diseñada considerando el procesamiento
local y la protección de las configuraciones personales.

- El audio del micrófono se procesa localmente para
  realizar el reconocimiento de voz.
- El reconocimiento de voz local no requiere una API
  de transcripción en la nube.
- La configuración de rutinas personales se excluye de Git.
- Las variables de entorno y los archivos de configuración
  local se excluyen de Git.
- Las grabaciones, bases de datos, registros y modelos
  locales de inteligencia artificial se excluyen de Git.
- La síntesis de voz neuronal utiliza Edge TTS y requiere
  conexión a internet.
- El texto enviado para la síntesis de voz neuronal
  es procesado por un servicio externo.

Actualmente, AURA no es una asistente completamente
independiente de internet.

## Arquitectura del proyecto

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

## Tecnologías

| Tecnología | Propósito |
|---|---|
| Python 3.12 | Desarrollo principal |
| Edge TTS | Síntesis de voz neuronal |
| Pygame | Reproducción de audio |
| Faster Whisper | Reconocimiento de voz local |
| CTranslate2 | Inferencia optimizada de modelos |
| SoundDevice | Captura de audio mediante micrófono |
| NumPy | Procesamiento de audio |
| Psutil | Monitoreo del rendimiento del sistema |
| PowerShell | Integración con Windows y monitoreo de GPU |
| JSON | Configuración de rutinas personalizadas |
| Git | Control de versiones |
| GitHub | Alojamiento del código y documentación |

## Instalación

### 1. Clonar el repositorio

```powershell
git clone https://github.com/AlexeiVazquez/AURA-AI-Assistant.git
cd AURA-AI-Assistant
```

### 2. Crear un entorno virtual

```powershell
python -m venv .venv
```

### 3. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```powershell
python -m pip install -r requirements.txt
```

### 5. Configurar tu nombre

Para la sesión actual:

```powershell
$env:AURA_USER_NAME = "Tu nombre"
```

Para una configuración permanente:

```powershell
[Environment]::SetEnvironmentVariable("AURA_USER_NAME", "Tu nombre", "User")
```

Reinicia la terminal para cargar la configuración permanente.

### 6. Ejecutar AURA

```powershell
python main.py
```

### 7. Activar la interacción por voz

Introduce el siguiente comando:

```text
modo voz
```

Espera a que el modelo de reconocimiento de voz termine
de inicializarse antes de interactuar con AURA.

## Pruebas

AURA incluye scripts de pruebas independientes para
sus componentes de interacción por voz.

### Síntesis de voz neuronal

```powershell
python voice_test.py
```

### Captura de audio mediante micrófono

```powershell
python microphone_test.py
```

### Reconocimiento de voz

```powershell
python listener_test.py
```

### Detección de la palabra de activación

```powershell
python wake_word_test.py
```

### Validación de dependencias

```powershell
python -m pip check
```

## Requisitos

- Windows 10 u 11.
- Python 3.12.
- Conexión a internet para la síntesis de voz neuronal.
- Conexión a internet para la descarga inicial del
  modelo de reconocimiento de voz.
- Dispositivo de salida de audio.
- Micrófono compatible para la interacción por voz.
- Memoria RAM y almacenamiento suficientes para el
  modelo de reconocimiento de voz.
- PowerShell.
- Contadores de rendimiento de GPU compatibles con Windows.

## Limitaciones actuales

- Los comandos se procesan mediante reglas predefinidas.
- La integración de modelos de lenguaje de gran tamaño
  (LLM) se encuentra planificada.
- El reconocimiento de voz está optimizado para español.
- La precisión del reconocimiento depende de la pronunciación,
  la calidad del micrófono y el ruido ambiental.
- Las palabras con pronunciaciones similares pueden
  reconocerse incorrectamente de manera ocasional.
- La latencia del reconocimiento depende del hardware disponible.
- La detección de la palabra de activación depende de
  la transcripción de voz.
- La interrupción mediante voz durante la reproducción
  de una respuesta todavía no está implementada.
- El monitoreo de GPU depende de los contadores de
  rendimiento disponibles en Windows.
- La utilización de GPU es una estimación basada en
  los motores gráficos.
- La temperatura de GPU y la detección de capacidad
  total de VRAM todavía no están implementadas.
- La detección de aplicaciones depende de las aplicaciones
  compatibles y registradas en el menú Inicio de Windows.
- La síntesis de voz neuronal requiere conexión a internet.

## Plan de desarrollo

| Versión | Objetivo | Estado |
|---|---|---|
| v0.1.0 | Arquitectura inicial y voz neuronal | Completado |
| v0.2.0 | First Actions — Automatización y rutinas | Completado |
| v0.3.0 | Listening — Reconocimiento de voz | Completado |
| v0.4.0 | Intelligence — Integración de IA | Planificado |
| v0.5.0 | Memory — Memoria y contexto persistente | Planificado |
| v0.6.0 | Awakening — Inicio automático | Planificado |
| v0.7.0 | Analytics — Recolección y análisis de datos | Planificado |
| v0.8.0 | Interface — Interfaz gráfica | Planificado |
| v0.9.0 | Proactive — Asistencia inteligente proactiva | Planificado |
| v1.0.0 | Primera versión estable | Planificado |

## Estado del proyecto

**Versión 0.3.0 — Listening (Escucha)**

AURA se encuentra en desarrollo activo como un
proyecto personal de aprendizaje y portafolio profesional
enfocado en inteligencia artificial, automatización,
desarrollo de software y análisis de datos.

La tercera etapa de desarrollo introduce el reconocimiento
de voz local, la activación mediante palabras clave,
la captura dinámica de audio y la interacción natural
mediante comandos de voz.

El proyecto sigue un enfoque de desarrollo incremental,
incorporando nuevas funcionalidades mediante etapas
independientes de desarrollo.

## Autor

**Alexei Bladimir Vázquez Murrieta**

GitHub: [AlexeiVazquez](https://github.com/AlexeiVazquez)

## Licencia

Este proyecto se encuentra bajo la licencia MIT.

Consulta el archivo [LICENSE](LICENSE) para más información.
