from rag.loader import load_pdf
from rag.chunker import chunk_text

text = load_pdf("data/projectsummary.pdf")

chunks = chunk_text(text)

print(f"Total Chunks: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0])

print("\nSecond Chunk:\n")
print(chunks[1])