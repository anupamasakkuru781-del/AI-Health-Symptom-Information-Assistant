"""
error_handling.py

Centralized error handling for the
AI Health Symptom Information Assistant.

Member 3
"""

import traceback

from utils.logger import (
    log_error,
    log_exception
)

from utils.constants import (
    ERROR_API,
    ERROR_CONNECTION,
    ERROR_EMPTY_QUESTION,
    ERROR_NO_DOCUMENT,
    ERROR_UNKNOWN
)

# ==========================================================
# Empty Question
# ==========================================================

def validate_question(question):
    """
    Validate user question.
    """

    if question is None:
        raise ValueError(ERROR_EMPTY_QUESTION)

    if question.strip() == "":
        raise ValueError(ERROR_EMPTY_QUESTION)

    return True


# ==========================================================
# Uploaded Documents
# ==========================================================

def validate_documents(documents):
    """
    Validate uploaded documents.
    """

    if documents is None:
        raise FileNotFoundError(ERROR_NO_DOCUMENT)

    if len(documents) == 0:
        raise FileNotFoundError(ERROR_NO_DOCUMENT)

    return True


# ==========================================================
# Handle Exceptions
# ==========================================================

def handle_exception(error):
    """
    Return readable error message.
    """

    log_error(str(error))

    return f"❌ {str(error)}"


# ==========================================================
# API Error
# ==========================================================

def api_error(error):
    """
    Handle API errors.
    """

    log_error(str(error))

    return ERROR_API


# ==========================================================
# Connection Error
# ==========================================================

def connection_error(error):
    """
    Handle connection problems.
    """

    log_error(str(error))

    return ERROR_CONNECTION


# ==========================================================
# Unknown Error
# ==========================================================

def unknown_error(error):
    """
    Handle unexpected exceptions.
    """

    log_error(str(error))

    return ERROR_UNKNOWN


# ==========================================================
# Print Full Traceback
# ==========================================================

def print_trace(error):
    """
    Print traceback.
    """

    traceback.print_exc()

    log_exception(error)


# ==========================================================
# Safe Execution Wrapper
# ==========================================================

def safe_execute(function, *args, **kwargs):
    """
    Execute a function safely.
    """

    try:

        return function(*args, **kwargs)

    except Exception as error:

        log_exception(error)

        return f"❌ {str(error)}"


# ==========================================================
# Validate Response
# ==========================================================

def validate_response(response):
    """
    Validate AI response.
    """

    if response is None:

        return False

    if isinstance(response, str):

        if response.strip() == "":

            return False

    return True


# ==========================================================
# Generic Error Formatter
# ==========================================================

def format_error(error):
    """
    Return formatted error.
    """

    return {
        "success": False,
        "message": str(error)
    }


# ==========================================================
# Success Formatter
# ==========================================================

def format_success(message):

    return {
        "success": True,
        "message": message
    }