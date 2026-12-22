# My Jarvis

A personal voice-enabled desktop assistant built with Python, powered by the Google Gemini API (`google-genai`) with automatic function calling, local Speech-to-Text (`faster-whisper`), and neural Text-to-Speech (`edge-tts`).

## Features

- **Natural Language Brain (`brain.py`)** — Uses Gemini function calling with automatic fallback across models when a server encounters high demand (`503 UNAVAILABLE`).
- **PC & Web Tools (`tools.py`)** — Supports checking the current date/time, opening websites in the default browser, and launching Windows applications (Notepad, Calculator).
- **Voice Input (`audio_in.py`)** — Records microphone input with `sounddevice` and transcribes it locally using `faster-whisper` (`base` model, CPU `int8`), including basic mic signal level diagnostics.
- **Voice Output (`audio_out.py`)** — Generates natural speech via `edge-tts` (`en-GB-RyanNeural` by default) and plays audio reliably on Windows using `pygame`.
- **Hybrid CLI & Voice Loop (`main.py`)** — Press `Enter` to speak a command, or type a command directly.

## Project Structure

```text
my-jarvis/
├── audio_in.py       # Microphone recording & local Whisper STT
├── audio_out.py      # Edge TTS generation & pygame audio playback
├── brain.py          # Gemini client, tool wiring & model fallback
├── main.py           # Main voice/text interaction loop
├── tools.py          # Callable actions (time, websites, Windows apps)
├── requirements.txt  # Python dependencies
├── .gitignore        # Excludes .env, venv, caches, logs & temp audio
└── README.md



Prerequisites
Python 3.12 (Windows)

A Google Gemini API key from Google AI Studio

A working microphone and speakers/headphones

Setup & Installation
Clone the repository

PowerShell
git clone [https://github.com/AbhiDevp151/my-jarvis.git](https://github.com/AbhiDevp151/my-jarvis.git)
cd my-jarvis
Create and activate a virtual environment

PowerShell
python -m venv venv
.\venv\Scripts\activate
Install dependencies

PowerShell
pip install -r requirements.txt
Configure your API key
Create a .env file in the root directory (next to main.py):

Code snippet
GEMINI_API_KEY=your_api_key_here
Usage
Run the assistant:

PowerShell
python main.py
Press Enter to talk (5-second recording window by default), or type your message and press Enter.

Say or type quit / exit to shut down.

Example Commands
"What time is it?"

"Open Notepad"

"Open youtube.com"

Note: On the first run, faster-whisper downloads the base model (~140 MB) once and caches it locally.

Customization
Voice: Change the voice parameter in audio_out.py (for example, en-IN-PrabhatNeural for an Indian English voice).

Add new tools: Define a Python function with type hints and a docstring in tools.py, then add it to the tools=[...] list in brain.py.

Microphone selection: If the wrong mic is picked up, list devices with python -c "import sounddevice as sd; print(sd.query_devices())" and set sd.default.device = <index> in audio_in.py.

Roadmap
[ ] Global hotkey (Ctrl + Alt + J) or wake word (openwakeword) trigger

[ ] Voice Activity Detection (VAD) instead of fixed recording duration

[ ] Silent background auto-start on Windows boot (shell:startup)

[ ] Persistent memory with SQLite

[ ] Additional tools (system stats via psutil, VS Code launcher, file search)

License
This project is open source and available for personal and educational use.
