"""
logger.py

Logging utility for the
AI Health Symptom Information Assistant.

Member 3
"""

import logging
from pathlib import Path

from utils.config import (
    LOG_FILE,
    LOG_LEVEL,
    LOG_DIR
)

# ----------------------------------------------------
# Create Logs Directory
# ----------------------------------------------------

Path(LOG_DIR).mkdir(
    parents=True,
    exist_ok=True
)

# ----------------------------------------------------
# Configure Logger
# ----------------------------------------------------

logging.basicConfig(
    level=getattr(logging, LOG_LEVEL),
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("AIHealthAssistant")

# ----------------------------------------------------
# Logging Functions
# ----------------------------------------------------

def log_info(message):
    """
    Log an information message.
    """
    logger.info(message)


def log_warning(message):
    """
    Log a warning message.
    """
    logger.warning(message)


def log_error(message):
    """
    Log an error message.
    """
    logger.error(message)


def log_debug(message):
    """
    Log a debug message.
    """
    logger.debug(message)


def log_exception(exception):
    """
    Log an exception with traceback.
    """
    logger.exception(exception)

# ----------------------------------------------------
# Application Logs
# ----------------------------------------------------

def application_started():
    log_info("Application Started")


def application_closed():
    log_info("Application Closed")

# ----------------------------------------------------
# Upload Logs
# ----------------------------------------------------

def document_uploaded(filename):
    log_info(f"Document Uploaded : {filename}")


def document_deleted(filename):
    log_info(f"Document Deleted : {filename}")

# ----------------------------------------------------
# Chat Logs
# ----------------------------------------------------

def user_question(question):
    log_info(f"User Question : {question}")


def ai_response():
    log_info("AI Response Generated")

# ----------------------------------------------------
# Search Logs
# ----------------------------------------------------

def search_query(keyword):
    log_info(f"Document Search : {keyword}")

# ----------------------------------------------------
# API Logs
# ----------------------------------------------------

def api_connected():
    log_info("Connected to RAG Pipeline")


def api_failed(error):
    log_error(f"API Error : {error}")

# ----------------------------------------------------
# File Logs
# ----------------------------------------------------

def file_saved(filename):
    log_info(f"Saved File : {filename}")

# ----------------------------------------------------
# General Logs
# ----------------------------------------------------

def custom_log(message):
    log_info(message)