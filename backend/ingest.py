import chromadb
from pypdf import PdfReader

chroma_client = chromadb.Client()
collection = chroma_client.create_collection("knowledge_base")

def ingest_pdf(file_path: str):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    chunks = [text[i:i+500] for i in range(0, len(text), 500)]
    for idx, chunk in enumerate(chunks):
        collection.add(documents=[chunk], ids=[f"doc_{idx}"])

if __name__ == "__main__":
    ingest_pdf("faq.pdf")  # Replace with your own file
