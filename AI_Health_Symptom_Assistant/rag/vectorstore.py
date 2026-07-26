"""
vectorstore.py

Creates and manages the FAISS vector database.
"""

import faiss
import numpy as np


def create_vector_store(embeddings):
    """
    Create a FAISS vector index.

    Parameters
    ----------
    embeddings : numpy.ndarray

    Returns
    -------
    faiss.Index
    """

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def total_vectors(index):
    """
    Return total vectors stored.
    """

    return index.ntotal


def save_vector_store(index, file_path="vectorstore.faiss"):
    """
    Save FAISS index to disk.
    """

    faiss.write_index(index, file_path)


def load_vector_store(file_path="vectorstore.faiss"):
    """
    Load FAISS index from disk.
    """

    return faiss.read_index(file_path)