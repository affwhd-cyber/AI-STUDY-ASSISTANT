import chromadb
import PyPDF2
import os

client = chromadb.PersistentClient(path="vector_db")
collection = client.get_or_create_collection(name="study_docs")


def extract_text(pdf_path):
    text = ""
    pdf = PyPDF2.PdfReader(pdf_path)

    for page in pdf.pages:
        if page.extract_text():
            text += page.extract_text()

    return text


def split_text(text, chunk_size=800):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def add_pdf_to_db(pdf_path):
    text = extract_text(pdf_path)
    chunks = split_text(text)

    for i, chunk in enumerate(chunks):
        collection.add(
            ids=[f"{os.path.basename(pdf_path)}_{i}"],
            documents=[chunk]
        )


def search_docs(query):
    result = collection.query(
        query_texts=[query],
        n_results=3
    )

    if result["documents"]:
        return "\n".join(result["documents"][0])

    return ""

print("Memulai proses embedding...")

add_pdf_to_db("data/AI.pdf")

print("Embedding selesai!")