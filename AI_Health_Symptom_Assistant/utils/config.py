"""
config.py

Loads application configuration and environment variables.

Member 3
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# ----------------------------------------------------
# Project Root
# ----------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ----------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------

load_dotenv(PROJECT_ROOT / ".env")

# ----------------------------------------------------
# Gemini API Key
# ----------------------------------------------------

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

# ----------------------------------------------------
# Project Directories
# ----------------------------------------------------

DATA_DIR = PROJECT_ROOT / "data"

UPLOAD_DIR = PROJECT_ROOT / "uploads"

LOG_DIR = PROJECT_ROOT / "logs"

CHAT_DIR = PROJECT_ROOT / "chat_history"

# ----------------------------------------------------
# Create Missing Directories
# ----------------------------------------------------

for folder in [
    DATA_DIR,
    UPLOAD_DIR,
    LOG_DIR,
    CHAT_DIR
]:
    folder.mkdir(exist_ok=True)

# ----------------------------------------------------
# Application Configuration
# ----------------------------------------------------

APP_NAME = "AI Health Symptom Information Assistant"

VERSION = "1.0"

AUTHOR = "Team Project"

# ----------------------------------------------------
# File Upload Configuration
# ----------------------------------------------------

MAX_UPLOAD_SIZE_MB = 25

SUPPORTED_FILE_TYPES = [
    ".pdf",
    ".docx",
    ".txt"
]

# ----------------------------------------------------
# Chat Configuration
# ----------------------------------------------------

MAX_CHAT_HISTORY = 100

DEFAULT_RESPONSE = (
    "Unable to generate a response."
)

# ----------------------------------------------------
# Logging
# ----------------------------------------------------

LOG_FILE = LOG_DIR / "application.log"

LOG_LEVEL = "INFO"

# ----------------------------------------------------
# Debug Mode
# ----------------------------------------------------

DEBUG = True