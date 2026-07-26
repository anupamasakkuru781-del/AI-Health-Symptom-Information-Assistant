"""
api.py

Connects Member 1's frontend with
Member 2's RAG Pipeline.

Member 3
"""

from rag_pipeline import (
    ask_pdf,
    get_document_info,
    search_document
)

from utils.logger import (
    user_question,
    ai_response,
    api_failed
)

from utils.error_handling import (
    validate_question,
    safe_execute
)


# =====================================================
# Ask AI
# =====================================================

def get_ai_response(question):

    """
    Generate AI response using the RAG pipeline.
    """

    try:

        validate_question(question)

        user_question(question)

        response = safe_execute(
            ask_pdf,
            question
        )

        ai_response()

        return response

    except Exception as error:

        api_failed(error)

        return f"❌ {str(error)}"


# =====================================================
# Search Uploaded Documents
# =====================================================

def search_uploaded_documents(keyword):

    """
    Search uploaded document.
    """

    try:

        validate_question(keyword)

        return safe_execute(
            search_document,
            keyword
        )

    except Exception as error:

        api_failed(error)

        return f"❌ {str(error)}"


# =====================================================
# Document Statistics
# =====================================================

def get_statistics():

    """
    Return processed document information.
    """

    try:

        return get_document_info()

    except Exception as error:

        api_failed(error)

        return {}