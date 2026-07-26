"""
retriever.py

Retrieves the most relevant chunks from the FAISS vector database.
"""

import numpy as np

from rag.embeddings import get_embedding_model


def retrieve(query, index, chunks, top_k=5):
    """
    Retrieve the most relevant text chunks.

    Parameters
    ----------
    query : str
    index : faiss.Index
    chunks : list
    top_k : int

    Returns
    -------
    list
    """

    model = get_embedding_model()

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = query_embedding.astype(np.float32)

    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for rank, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        distance = float(distances[0][rank])

        confidence = round(
            (1 / (1 + distance)) * 100,
            2
        )

        results.append({
            "chunk_id": idx,
            "distance": float(distances[0][rank]),
            "confidence": confidence,
            "text": chunks[idx]
        })

    return results