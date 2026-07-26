from rag.loader import load_pdf

pdf_path = "data/projectsummary.pdf"

text = load_pdf(pdf_path)

print("=" * 50)
print("PDF CONTENT")
print("=" * 50)

print(text)