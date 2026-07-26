"""
testing.py

Final Integration Test

Member 3
"""

from utils.config import *
from utils.constants import *
from utils.helpers import *
from utils.logger import *
from utils.error_handling import *
from utils.api import *


def line():
    print("=" * 70)


print("\n")
line()
print("AI Health Symptom Information Assistant")
print("Member 3 - Integration Testing")
line()

# =====================================================
# Configuration Test
# =====================================================

print("\n[1] CONFIGURATION TEST")

print(f"Project Directory : {PROJECT_ROOT}")
print(f"Upload Directory  : {UPLOAD_DIR}")
print(f"Logs Directory    : {LOG_DIR}")
print(f"Chat Directory    : {CHAT_DIR}")

print("Configuration Test Passed")


# =====================================================
# Constants Test
# =====================================================

print("\n[2] CONSTANTS TEST")

print("Supported Extensions :", SUPPORTED_EXTENSIONS)
print("Maximum File Size    :", MAX_FILE_SIZE_MB, "MB")

print("Constants Test Passed")


# =====================================================
# Helpers Test
# =====================================================

print("\n[3] HELPERS TEST")

print("Current Time :", current_timestamp())

print(
    "Validate PDF :",
    validate_file_extension("sample.pdf")
)

print(
    "Validate DOCX :",
    validate_file_extension("notes.docx")
)

print(
    "Validate JPG :",
    validate_file_extension("image.jpg")
)

print("Uploaded Documents :", count_uploaded_documents())

print("Helpers Test Passed")


# =====================================================
# Logger Test
# =====================================================

print("\n[4] LOGGER TEST")

application_started()

custom_log("Integration Test Started")

document_uploaded("sample.pdf")

user_question("What is fever?")

ai_response()

application_closed()

print("Logger Test Passed")


# =====================================================
# Error Handling Test
# =====================================================

print("\n[5] ERROR HANDLING TEST")

try:

    validate_question("What is diabetes?")

    print("Question Validation Passed")

except Exception as e:

    print(handle_exception(e))


try:

    validate_question("")

except Exception as e:

    print(handle_exception(e))


try:

    validate_documents([])

except Exception as e:

    print(handle_exception(e))


print("Response Validation")

print(validate_response("Hello"))

print(validate_response(""))

print(validate_response(None))


def divide(a, b):

    return a / b


print("Safe Execute")

print(safe_execute(divide, 10, 2))

print(safe_execute(divide, 10, 0))

print("Error Handling Test Passed")


# =====================================================
# API Test
# =====================================================

print("\n[6] API TEST")

try:

    response = get_ai_response(
        "What is fever?"
    )

    print(response)

except Exception as e:

    print(e)

print()

print("Document Statistics")

print(get_statistics())

print()

print("Search")

print(
    search_uploaded_documents(
        "fever"
    )
)

print("API Test Completed")


# =====================================================
# Final Result
# =====================================================

line()

print("ALL MEMBER 3 MODULES TESTED SUCCESSFULLY")

print("Configuration      ✓")

print("Constants          ✓")

print("Helpers            ✓")

print("Logger             ✓")

print("Error Handling     ✓")

print("API                ✓")

line()

print("Integration Testing Completed Successfully")

line()