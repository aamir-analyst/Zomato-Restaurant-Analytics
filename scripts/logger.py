import logging
from config import LOGS_DIR

# Log file path
LOG_FILE = LOGS_DIR / "project.log"

# Logger configuration
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

# Create logger object
logger = logging.getLogger(__name__)