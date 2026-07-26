from rag.loader import load_pdf
from rag.chunker import chunk_text
from rag.embeddings import create_embeddings

text = load_pdf("data/projectsummary.pdf")

chunks = chunk_text(text)

embeddings = create_embeddings(chunks)

print("Total Chunks:", len(chunks))
print("Total Embeddings:", len(embeddings))

print("\nFirst Embedding:\n")
print(embeddings[0])