"""
constants.py

Application-wide constants.

Member 3
"""

# ----------------------------------------------------
# Application
# ----------------------------------------------------

APP_TITLE = "AI Health Symptom Information Assistant"

VERSION = "1.0"

# ----------------------------------------------------
# Supported Documents
# ----------------------------------------------------

SUPPORTED_EXTENSIONS = [
    ".pdf",
    ".docx",
    ".txt"
]

# ----------------------------------------------------
# Upload
# ----------------------------------------------------

MAX_UPLOAD_FILES = 10

MAX_FILE_SIZE_MB = 25

# ----------------------------------------------------
# RAG Configuration
# ----------------------------------------------------

DEFAULT_TOP_K = 5

DEFAULT_CHUNK_SIZE = 500

DEFAULT_CHUNK_OVERLAP = 100

# ----------------------------------------------------
# Medical Disclaimer
# ----------------------------------------------------

MEDICAL_DISCLAIMER = """
⚠ Medical Disclaimer

This application provides educational health information only.

It is NOT a medical diagnosis.

Always consult a qualified healthcare professional.

If you are experiencing a medical emergency,
contact your nearest hospital immediately.
"""

# ----------------------------------------------------
# Empty Messages
# ----------------------------------------------------

EMPTY_CHAT_MESSAGE = (
    "No previous conversations found."
)

EMPTY_DOCUMENT_MESSAGE = (
    "No medical documents uploaded."
)

# ----------------------------------------------------
# Success Messages
# ----------------------------------------------------

UPLOAD_SUCCESS = (
    "Documents uploaded successfully."
)

CHAT_CLEARED = (
    "Chat history cleared."
)

PROCESSING_COMPLETE = (
    "Document processing completed successfully."
)

# ----------------------------------------------------
# Error Messages
# ----------------------------------------------------

ERROR_NO_DOCUMENT = (
    "Please upload at least one document."
)

ERROR_EMPTY_QUESTION = (
    "Please enter your question."
)

ERROR_API = (
    "Unable to generate a response."
)

ERROR_CONNECTION = (
    "Unable to connect to the AI service."
)

ERROR_UNKNOWN = (
    "An unexpected error occurred."
)

# ----------------------------------------------------
# Logger Messages
# ----------------------------------------------------

LOG_START = "Application Started"

LOG_STOP = "Application Closed"

LOG_UPLOAD = "Document Uploaded"

LOG_CHAT = "User Asked Question"

LOG_ERROR = "Application Error"

# ----------------------------------------------------
# Icons
# ----------------------------------------------------

ICON_HOME = "🏠"

ICON_CHAT = "💬"

ICON_UPLOAD = "📄"

ICON_HEALTH = "🩺"

ICON_WARNING = "⚠"

ICON_SUCCESS = "✅"

ICON_ERROR = "❌"

ICON_INFO = "ℹ"

# ----------------------------------------------------
# Footer
# ----------------------------------------------------

FOOTER = (
    "© 2026 AI Health Symptom Information Assistant | Version 1.0"
)