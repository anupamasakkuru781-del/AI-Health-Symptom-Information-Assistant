from rag.loader import load_pdf
from rag.chunker import chunk_text
from rag.embeddings import create_embeddings
from rag.vectorstore import create_vector_store

text = load_pdf("data/projectsummary.pdf")

chunks = chunk_text(text)

embeddings = create_embeddings(chunks)

index = create_vector_store(embeddings)

print("Total vectors stored:", index.ntotal)