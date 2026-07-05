import json
from pathlib import Path

from config import LOGS_DIR

PROGRESS_FILE = LOGS_DIR / "progress.json"


def save_progress(index):

    with open(PROGRESS_FILE, "w") as f:

        json.dump(
            {"last_index": index},
            f
        )


def load_progress():

    if not PROGRESS_FILE.exists():

        return 0

    with open(PROGRESS_FILE) as f:

        data = json.load(f)

    return data.get("last_index", 0)