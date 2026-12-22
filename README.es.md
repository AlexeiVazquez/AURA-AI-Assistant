# AURA — Adaptive User Routine Assistant

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Plataforma](https://img.shields.io/badge/Plataforma-Windows-blue)
![Versión](https://img.shields.io/badge/Versión-0.2.0-purple)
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

### Automatización de Windows

- Apertura de aplicaciones de Windows.
- Detección automática de aplicaciones instaladas.
- Reconocimiento de alias de aplicaciones.
- Apertura de sitios web mediante el navegador predeterminado.
- Manejo de comandos no reconocidos y errores de aplicaciones.

### Rutinas personalizadas

- Modo gaming.
- Modo programación.
- Modo estudio.
- Rutinas personalizables mediante archivos JSON.
- Generación automática de la configuración local.
- Ejecución secuencial de aplicaciones y sitios web.

### Monitoreo del sistema

- Porcentaje de utilización del procesador (CPU).
- Utilización y capacidad disponible de memoria RAM.
- Detección automática del modelo de tarjeta gráfica.
- Porcentaje estimado de utilización de la GPU.
- Uso de memoria gráfica dedicada (VRAM).

## Comandos disponibles

Actualmente, AURA acepta comandos de texto en español.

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

    config/routines.default.json

Durante la primera ejecución, AURA genera automáticamente:

    config/routines.local.json

El usuario puede modificar su configuración local sin
necesidad de cambiar el código fuente de Python.

La configuración local se excluye de Git para proteger
las preferencias personales del usuario.

Es necesario reiniciar AURA después de modificar
la configuración.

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
│   └── speaker.py
├── .gitignore
├── LICENSE
├── main.py
├── README.md
├── README.es.md
├── requirements.txt
└── voice_test.py
```

## Tecnologías

| Tecnología | Propósito |
|---|---|
| Python 3.12 | Desarrollo principal |
| Edge TTS | Síntesis de voz neuronal |
| Pygame | Reproducción de audio |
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

## Requisitos

- Windows 10 u 11.
- Python 3.12.
- Conexión a internet para la síntesis de voz neuronal.
- Dispositivo de salida de audio.
- PowerShell.
- Contadores de rendimiento de GPU compatibles con Windows.

## Limitaciones actuales

- Los comandos se introducen mediante el teclado.
- El reconocimiento de voz mediante micrófono todavía
  no está implementado.
- La integración de modelos de inteligencia artificial
  se encuentra planificada.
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
| v0.3.0 | Listening — Reconocimiento de voz | Planificado |
| v0.4.0 | Intelligence — Integración de IA | Planificado |
| v0.5.0 | Memory — Memoria y contexto persistente | Planificado |
| v0.6.0 | Awakening — Inicio automático | Planificado |
| v0.7.0 | Analytics — Recolección y análisis de datos | Planificado |
| v0.8.0 | Interface — Interfaz gráfica | Planificado |
| v0.9.0 | Proactive — Asistencia inteligente proactiva | Planificado |
| v1.0.0 | Primera versión estable | Planificado |

## Estado del proyecto

**Versión 0.2.0 — First Actions (Primeras acciones)**

AURA se encuentra en desarrollo activo como un
proyecto personal de aprendizaje y portafolio profesional
enfocado en inteligencia artificial, automatización,
desarrollo de software y análisis de datos.

El proyecto sigue un enfoque de desarrollo incremental,
incorporando nuevas funcionalidades mediante etapas
independientes de desarrollo.

## Autor

**Alexei Bladimir Vázquez Murrieta**

GitHub: [AlexeiVazquez](https://github.com/AlexeiVazquez)

## Licencia

Este proyecto se encuentra bajo la licencia MIT.

Consulta el archivo [LICENSE](LICENSE) para más información.