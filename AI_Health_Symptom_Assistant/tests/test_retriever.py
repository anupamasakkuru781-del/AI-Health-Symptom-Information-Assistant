from sentence_transformers import SentenceTransformer

from rag.loader import load_pdf
from rag.chunker import chunk_text
from rag.embeddings import create_embeddings
from rag.vectorstore import create_vector_store
from rag.retriever import retrieve

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load PDF
text = load_pdf("data/projectsummary.pdf")

# Chunk it
chunks = chunk_text(text)

# Create embeddings
embeddings = create_embeddings(chunks)

# Create FAISS index
index = create_vector_store(embeddings)

# Ask a question
query = input("Ask a question: ")

results = retrieve(query, model, index, chunks)

print("\nRetrieved Context:\n")

for chunk in results:
    print(chunk)