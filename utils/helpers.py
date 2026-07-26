"""
helpers.py

Helper functions for the
AI Health Symptom Information Assistant.

Member 3
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

from utils.config import (
    UPLOAD_DIR,
    CHAT_DIR
)

from utils.constants import (
    SUPPORTED_EXTENSIONS,
    MAX_FILE_SIZE_MB
)

# =====================================================
# Create Folder
# =====================================================

def create_directory(directory):

    """
    Create directory if it does not exist.
    """

    Path(directory).mkdir(
        parents=True,
        exist_ok=True
    )


# =====================================================
# Save Uploaded File
# =====================================================

def save_uploaded_file(uploaded_file):

    """
    Save uploaded file into uploads folder.
    """

    create_directory(UPLOAD_DIR)

    destination = UPLOAD_DIR / uploaded_file.name

    with open(destination, "wb") as file:

        file.write(uploaded_file.getbuffer())

    return str(destination)


# =====================================================
# Delete Uploaded File
# =====================================================

def delete_uploaded_file(file_path):

    """
    Delete uploaded document.
    """

    if os.path.exists(file_path):

        os.remove(file_path)

        return True

    return False


# =====================================================
# Validate File Extension
# =====================================================

def validate_file_extension(filename):

    """
    Check supported file type.
    """

    extension = Path(filename).suffix.lower()

    return extension in SUPPORTED_EXTENSIONS


# =====================================================
# Validate File Size
# =====================================================

def validate_file_size(file_size):

    """
    Validate uploaded file size.
    """

    size_mb = file_size / (1024 * 1024)

    return size_mb <= MAX_FILE_SIZE_MB


# =====================================================
# Get File Size
# =====================================================

def get_file_size(file_path):

    """
    Return file size in MB.
    """

    if not os.path.exists(file_path):

        return 0

    size = os.path.getsize(file_path)

    return round(size / (1024 * 1024), 2)


# =====================================================
# Get Current Time
# =====================================================

def current_timestamp():

    """
    Return current timestamp.
    """

    return datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )


# =====================================================
# Save Chat History
# =====================================================

def save_chat_history(chat_history):

    """
    Save conversation into chat_history folder.
    """

    create_directory(CHAT_DIR)

    filename = datetime.now().strftime(
        "chat_%Y%m%d_%H%M%S.txt"
    )

    filepath = CHAT_DIR / filename

    with open(
        filepath,
        "w",
        encoding="utf-8"
    ) as file:

        for role, message in chat_history:

            file.write(f"{role}\n")

            file.write(f"{message}\n\n")

    return str(filepath)


# =====================================================
# Read Chat History
# =====================================================

def read_chat_history(file_path):

    """
    Read saved chat history.
    """

    if not os.path.exists(file_path):

        return ""

    with open(
        file_path,
        "r",
        encoding="utf-8"
    ) as file:

        return file.read()


# =====================================================
# Clear Upload Folder
# =====================================================

def clear_upload_folder():

    """
    Delete all uploaded files.
    """

    if not os.path.exists(UPLOAD_DIR):

        return

    for file in os.listdir(UPLOAD_DIR):

        path = os.path.join(
            UPLOAD_DIR,
            file
        )

        if os.path.isfile(path):

            os.remove(path)


# =====================================================
# Clear Chat Folder
# =====================================================

def clear_chat_history():

    """
    Delete all saved chats.
    """

    if not os.path.exists(CHAT_DIR):

        return

    shutil.rmtree(CHAT_DIR)

    os.makedirs(CHAT_DIR)


# =====================================================
# Count Uploaded Documents
# =====================================================

def count_uploaded_documents():

    """
    Count uploaded files.
    """

    if not os.path.exists(UPLOAD_DIR):

        return 0

    return len(os.listdir(UPLOAD_DIR))


# =====================================================
# List Uploaded Documents
# =====================================================

def list_uploaded_documents():

    """
    Return uploaded document names.
    """

    if not os.path.exists(UPLOAD_DIR):

        return []

    return os.listdir(UPLOAD_DIR)


# =====================================================
# File Exists
# =====================================================

def file_exists(file_path):

    """
    Check whether file exists.
    """

    return os.path.exists(file_path)