"""
rag_pipeline.py

Builds and manages the complete Retrieval-Augmented Generation (RAG) pipeline.
"""

import time

from rag.loader import load_document
from rag.chunker import chunk_text
from rag.embeddings import create_embeddings
from rag.vectorstore import (
    create_vector_store,
    total_vectors
)
from rag.retriever import retrieve

from chatbot.gemini import ask_gemini


# ---------------------------------------------------
# Global Variables
# ---------------------------------------------------

chunks = []
index = None
history = []

document_info = {
    "pages": 0,
    "chunks": 0,
    "embeddings": 0,
    "processing_time": 0
}


# ---------------------------------------------------
# Build Pipeline
# ---------------------------------------------------

def build_pipeline(file_paths, progress=None):

    global chunks
    global index
    global history
    global document_info

    if not file_paths:
        raise ValueError("No document uploaded.")

    start = time.time()

    all_text = ""
    total_pages = 0

    if progress:
        progress(0.10, desc="📄 Reading documents...")

    for file_path in file_paths:

        try:
            text, pages = load_document(file_path)

        except Exception as e:

            raise ValueError(
                f"Failed to read {file_path}\n{str(e)}"
            )

        if not text.strip():
            continue

        all_text += "\n\n" + text

        if isinstance(pages, int):
            total_pages += pages

    if not all_text.strip():

        raise ValueError(
            "No readable text found."
        )

    if progress:
        progress(0.35, desc="🧩 Splitting into chunks...")

    chunks = chunk_text(all_text)

    if not chunks:

        raise ValueError(
            "Unable to create chunks."
        )

    if progress:
        progress(0.60, desc="🧠 Creating embeddings...")

    embeddings = create_embeddings(chunks)

    if len(embeddings) == 0:

        raise ValueError(
            "Embedding generation failed."
        )

    if progress:
        progress(0.85, desc="📚 Building FAISS index...")

    index = create_vector_store(embeddings)

    history = []

    processing_time = round(
        time.time() - start,
        2
    )

    document_info = {
        "pages": total_pages if total_pages else "N/A",
        "chunks": len(chunks),
        "embeddings": total_vectors(index),
        "processing_time": processing_time
    }

    if progress:
        progress(1.0, desc="✅ Finished")

    return document_info

# ---------------------------------------------------
# Ask Question
# ---------------------------------------------------

def ask_pdf(question):

    global history

    if index is None:
        return """
⚠ No document has been processed yet.

Please upload one or more documents and click **Process Document** before asking a question.
"""

    question = question.strip()

    if not question:
        return "⚠ Please enter a question."

    try:

        retrieved_chunks = retrieve(
            query=question,
            index=index,
            chunks=chunks,
            top_k=3
        )

    except Exception as e:

        return f"❌ Retrieval Error:\n{str(e)}"

    if not retrieved_chunks:

        return (
            "I couldn't find any relevant information "
            "in the uploaded document."
        )

    # -----------------------------------------
    # Build Context
    # -----------------------------------------

    context = "\n\n".join(
        item["text"]
        for item in retrieved_chunks
    )

    # -----------------------------------------
    # Ask Gemini
    # -----------------------------------------

    try:

        answer = ask_gemini(
            question,
            context
        )

    except Exception as e:

        return f"❌ Gemini Error:\n{str(e)}"

    # -----------------------------------------
    # Confidence
    # -----------------------------------------

    highest_confidence = max(
        item["confidence"]
        for item in retrieved_chunks
    )

    answer += f"""

━━━━━━━━━━━━━━━━━━

📊 Similarity Score : {highest_confidence:.2f}%
"""

    # -----------------------------------------
    # Sources
    # -----------------------------------------

    answer += "\n\n━━━━━━━━━━━━━━━━━━\n"
    answer += "📚 Sources\n\n"

    for item in retrieved_chunks:

        answer += (
            f"• Chunk {item['chunk_id']}\n"
        )

    # -----------------------------------------
    # Save Chat History
    # -----------------------------------------

    history.append(
        {
            "question": question,
            "answer": answer
        }
    )

    if len(history) > 10:
        history.pop(0)

    return answer

# ---------------------------------------------------
# Search Document
# ---------------------------------------------------

def search_document(keyword):

    global chunks

    if not chunks:
        return """
⚠ No document has been processed yet.

Please upload one or more documents first.
"""

    keyword = keyword.strip()

    if not keyword:
        return (
            "⚠ Please enter a keyword."
        )

    keyword = keyword.lower()

    results = []

    for i, chunk in enumerate(chunks):

        if keyword in chunk.lower():

            preview = chunk[:500]

            if len(chunk) > 500:
                preview += "..."

    results.append(
f"""
🔎 Match {len(results)+1}

📄 Chunk : {i}

━━━━━━━━━━━━━━━━━━━━

{preview}

"""
)

    if not results:

        return (
            f'No matches found for "{keyword}".'
        )

    separator = "\n" + ("=" * 70) + "\n\n"

    return separator.join(results[:5])


# ---------------------------------------------------
# Document Statistics
# ---------------------------------------------------

def get_document_info():

    return document_info