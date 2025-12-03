from pathlib import Path
from dotenv import load_dotenv
import os

# ---------------------------------------------------------
# Project root + .env loading
# ---------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

# ---------------------------------------------------------
# Groq / LLM settings
# ---------------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_BASE_URL = os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

# ---------------------------------------------------------
# Drawing settings (bigger, cleaner)
# ---------------------------------------------------------
IMAGE_WIDTH = 2500
IMAGE_HEIGHT = 2500

MARGIN = 85

# Header bigger than normal rows
HEADER_HEIGHT = 120
ROW_HEIGHT = 90

# Base width for each column
COLUMN_WIDTH = 260



# Fonts (put these in data/fonts/)
#   data/fonts/DejaVuSans.ttf
#   data/fonts/DejaVuSans-Bold.ttf
FONT_PATH = str(PROJECT_ROOT / "data" / "fonts" / "DejaVuSans.ttf")
FONT_BOLD_PATH = str(PROJECT_ROOT / "data" / "fonts" / "DejaVuSans-Bold.ttf")

# Adjustable font sizes
FONT_SIZE_HEADER = 56
FONT_SIZE_CELL = 48
