import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ========== API Configuration ==========
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("API key missing! Add GEMINI_API_KEY in .env file.")

# ========== Audio Configuration ==========
SAMPLE_RATE = 16000  # Hz - Optimal for speech recognition
CHANNELS = 1         # Mono audio
RECORDING_DURATION = 5  # Default recording duration in seconds

# ========== TTS Configuration ==========
TTS_LANGUAGE = "english"  # english, hindi
TTS_ACCENT = "us"        # us, uk, indian, australian
TTS_GENDER = "male"      # male, female
TTS_SPEED = 1.0          # Speech rate (0.5-2.0)
TTS_VOLUME = 1.0         # Volume (0.0-1.0)

# ========== STT Configuration ==========
STT_LANGUAGE = "en-US"   # Language code for speech recognition

# ========== Database Configuration ==========
DATABASE_FILE = "agent_conversations.db"
DB_RETENTION_DAYS = 30   # Delete conversations older than this

# ========== Logging Configuration ==========
LOG_LEVEL = "INFO"
LOG_FILE = "agent.log"

# ========== Model Configuration ==========
MODEL_NAME = "gemini-1.5-flash"
MODEL_TEMPERATURE = 0.7
MODEL_TOP_P = 0.95

