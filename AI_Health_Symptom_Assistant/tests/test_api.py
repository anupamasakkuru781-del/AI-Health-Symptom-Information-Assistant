from utils.api import *

print("Testing API")

print()

response = get_ai_response(
    "What is fever?"
)

print(response)

print()

print("Statistics")

print(get_statistics())

print()

print("Search")

print(
    search_uploaded_documents(
        "fever"
    )
)

print()

print("API Test Completed")