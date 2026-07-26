"""
embeddings.py

Creates semantic embeddings using Hugging Face Sentence Transformers.
"""

from sentence_transformers import SentenceTransformer
import numpy as np

# ---------------------------------------------------
# Load embedding model only once when application starts
# ---------------------------------------------------

MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def get_embedding_model():
    """
    Return the loaded embedding model.
    """
    return model


def get_model_name():
    """
    Return embedding model name.
    """
    return MODEL_NAME


def create_embeddings(chunks):
    """
    Convert text chunks into embeddings.

    Parameters
    ----------
    chunks : list[str]

    Returns
    -------
    numpy.ndarray
    """

    embeddings = model.encode(
        chunks,
        batch_size=32,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings.astype(np.float32)