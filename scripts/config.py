from pathlib import Path

# ==================================================
# PROJECT ROOT
# ==================================================

BASE_DIR = Path(__file__).resolve().parent.parent

# ==================================================
# FOLDERS
# ==================================================

DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
CLEANED_DATA_DIR = DATA_DIR / "cleaned"

SCRIPTS_DIR = BASE_DIR / "scripts"
SQL_DIR = BASE_DIR / "sql"
REPORTS_DIR = BASE_DIR / "reports"
IMAGES_DIR = BASE_DIR / "images"
DASHBOARDS_DIR = BASE_DIR / "dashboards"
LOGS_DIR = BASE_DIR / "logs"
DOCS_DIR = BASE_DIR / "docs"
TESTS_DIR = BASE_DIR / "tests"

# ==================================================
# FILES
# ==================================================

RAW_DATA_FILE = RAW_DATA_DIR / "restaurants_raw.csv"
CLEANED_DATA_FILE = CLEANED_DATA_DIR / "restaurants_cleaned.csv"

# ==================================================
# CREATE DIRECTORIES IF NOT EXISTS
# ==================================================

folders = [
    RAW_DATA_DIR,
    CLEANED_DATA_DIR,
    SQL_DIR,
    REPORTS_DIR,
    IMAGES_DIR,
    DASHBOARDS_DIR,
    LOGS_DIR,
    DOCS_DIR,
    TESTS_DIR,
]

for folder in folders:
    folder.mkdir(parents=True, exist_ok=True)


BASE_URL = "https://www.zomato.com/ncr"

SCROLL_COUNT = 15
WAIT_TIME = 3

LOCATIONS = [
    "ghaziabad",
    "gurgaon",
    "noida",
    "greater-noida",
    "faridabad",
]