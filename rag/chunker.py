"""
chunker.py

Splits extracted PDF text into smaller overlapping chunks.
"""

def chunk_text(text, chunk_size=500, overlap=100):
    """
    Split text into overlapping chunks.

    Parameters:
        text (str): Extracted PDF text
        chunk_size (int): Maximum characters per chunk
        overlap (int): Number of overlapping characters

    Returns:
        list: List of text chunks
    """

    if not text:
        return []

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks