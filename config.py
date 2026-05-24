"""
config.py — Central configuration for Jarvis
All keys, paths, and tunable parameters live here.
Sensitive values are read from environment variables.
"""

import os
from pathlib import Path

# ─── Base Paths ──────────────────────────────────────────────────────────────
BASE_DIR = Path(__file__).parent.resolve()
LOGS_DIR = BASE_DIR / "logs"
MEMORY_DIR = BASE_DIR / "memory"
PLUGINS_DIR = BASE_DIR / "plugins"

LOGS_DIR.mkdir(exist_ok=True)
MEMORY_DIR.mkdir(exist_ok=True)

# ─── API Keys ─────────────────────────────────────────────────────────────────
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
# Add other keys as needed:
# SPOTIFY_CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "")
# SPOTIFY_CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "")

# ─── Wake Word ────────────────────────────────────────────────────────────────
WAKE_WORD: str = "hey jarvis"
WAKE_WORD_SENSITIVITY: float = 0.5   # 0.0 (strict) → 1.0 (lenient)

# ─── Speech-to-Text (Whisper) ────────────────────────────────────────────────
WHISPER_MODEL: str = "small"          # tiny | base | small | medium | large
WHISPER_LANGUAGE: str = "en"
RECORD_SAMPLE_RATE: int = 16_000
RECORD_CHANNELS: int = 1
SILENCE_THRESHOLD: float = 0.02      # RMS amplitude below which = silence
SILENCE_DURATION: float = 1.5        # seconds of silence → end of utterance
MAX_RECORD_SECONDS: int = 30

# ─── Text-to-Speech ───────────────────────────────────────────────────────────
TTS_ENGINE: str = "pyttsx3"          # "pyttsx3" | "gtts" | "elevenlabs"
TTS_RATE: int = 175                  # words per minute (pyttsx3)
TTS_VOLUME: float = 0.9
TTS_VOICE_INDEX: int = 0             # 0 = first available system voice

# ─── AI / LLM ─────────────────────────────────────────────────────────────────
LLM_MODEL: str = "llama-3.3-70b-versatile"
LLM_TEMPERATURE: float = 0.7
LLM_MAX_TOKENS: int = 512
SYSTEM_PROMPT: str = (
    "You are Jarvis, a highly capable, concise, and friendly AI assistant. "
    "You help with tasks, answer questions, and engage in natural conversation. "
    "Keep responses brief unless detail is requested. "
    "When a user wants to perform a system action (open app, search web, play music, etc.), "
    "reply with the action tag format: [ACTION:command_name|param]. "
    "For example: [ACTION:open_app|chrome] or [ACTION:web_search|python tutorials]. "
    "[ACTION:what_do_you_see|] — describe what camera sees. "
    "[ACTION:what_am_i_doing|] — describe user activity. "
    "[ACTION:am_i_productive|] — productivity check. "
    "[ACTION:enable_camera|] — turn camera on. "
    "[ACTION:disable_camera|] — turn camera off. "
    "[ACTION:switch_to_webcam|] — switch to external webcam. "
    "[ACTION:teach_object|name|description] — learn a new object. "
    "Otherwise, reply naturally."
)

# ─── Short-term Memory ────────────────────────────────────────────────────────
MAX_HISTORY_TURNS: int = 20          # conversation turns kept in RAM

# ─── Long-term Memory ─────────────────────────────────────────────────────────
LONG_TERM_MEMORY_FILE: Path = MEMORY_DIR / "user_preferences.json"
CONVERSATION_LOG_FILE: Path = MEMORY_DIR / "conversation_history.json"

# ─── Commands ─────────────────────────────────────────────────────────────────
DEFAULT_BROWSER: str = "chrome"
DEFAULT_EDITOR: str = "code"         # VS Code CLI name
MUSIC_PLAYER: str = "youtube"        # "youtube" | "spotify"

# Applications mapped to their executable names (cross-platform friendly)
APP_MAP: dict[str, list[str]] = {
    "chrome":    ["google-chrome", "chromium-browser", "chrome"],
    "firefox":   ["firefox"],
    "code":      ["code"],
    "vscode":    ["code"],
    "terminal":  ["gnome-terminal", "xterm", "cmd", "terminal"],
    "notepad":   ["notepad", "gedit", "nano"],
    "spotify":   ["spotify"],
    "vlc":       ["vlc"],
    "explorer":  ["nautilus", "explorer.exe", "finder"],
}

# ─── Logging ──────────────────────────────────────────────────────────────────
LOG_LEVEL: str = "INFO"              # DEBUG | INFO | WARNING | ERROR
LOG_FILE: Path = LOGS_DIR / "jarvis.log"
LOG_MAX_BYTES: int = 5 * 1024 * 1024   # 5 MB
LOG_BACKUP_COUNT: int = 3
