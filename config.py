from pathlib import Path

APP_NAME = "Email & Phone Extractor"
DIVIDER_WIDTH = 48

# Path(__file__).resolve() gets the absolute path of config.py, .parent gets its directory
BASE_DIR = Path(__file__).resolve().parent
RESULT_DIR = BASE_DIR / "result"
OUTPUT_FILE = RESULT_DIR / "extractor.json"

RESULT_DIR.mkdir(parents=True, exist_ok=True)
