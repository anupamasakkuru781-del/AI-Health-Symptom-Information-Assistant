from utils.error_handling import *

print("Testing Error Handling")

# -----------------------------
# Question Validation
# -----------------------------

try:

    validate_question("What causes fever?")

    print("Question Validation Passed")

except Exception as e:

    print(handle_exception(e))

# -----------------------------
# Empty Question
# -----------------------------

try:

    validate_question("")

except Exception as e:

    print(handle_exception(e))

# -----------------------------
# Document Validation
# -----------------------------

try:

    validate_documents([])

except Exception as e:

    print(handle_exception(e))

# -----------------------------
# Response Validation
# -----------------------------

print(validate_response("Hello"))

print(validate_response(""))

print(validate_response(None))

# -----------------------------
# Safe Execute
# -----------------------------

def divide(a, b):

    return a / b

print(safe_execute(divide, 10, 2))

print(safe_execute(divide, 10, 0))

print("Testing Completed")