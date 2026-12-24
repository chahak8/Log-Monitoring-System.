import logging
from pathlib import Path

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Create logs directory
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Define log file
LOG_FILE = LOG_DIR / "application.log"

# Create logger
logger = logging.getLogger("incident_api")

# Set logging level
logger.setLevel(logging.INFO)

# Avoid adding duplicate handlers
if not logger.handlers:

    # Write logs into a file
    file_handler = logging.FileHandler(LOG_FILE)

    # Display logs in terminal
    console_handler = logging.StreamHandler()

    # Define log format
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)