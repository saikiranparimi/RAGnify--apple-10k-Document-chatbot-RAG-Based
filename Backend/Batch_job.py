"""Build a local FAISS index from Apple's annual report."""

from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parent
pdf_path = BASE_DIR / "data" / "apple_10k_2026.pdf"

reader = PdfReader(pdf_path)

documents = []

for page_number, page in enumerate(reader.pages):
    text = page.extract_text() or ""

    document = Document(
        page_content=text,
        metadata={
            "source": pdf_path.relative_to(BASE_DIR).as_posix(),
            "page": page_number
        }
    )

    documents.append(document)


# STEP 2 : SPLIT DOCUMENTS INTO CHUNKS:-

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=2000,
    chunk_overlap=500
)

# loading chunks

chunks = text_splitter.split_documents(documents)

print("Number of documents:", len(documents))
print("Number of chunks:", len(chunks))


# STEP 3 : GENERATE EMBEDDINGS:-
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)


# STEP 4 : CREATE FAISS VECTOR STORE

vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)


# STEP 5: SAVE FAISS DATABASE

vectorstore.save_local(str(BASE_DIR / "faiss_db"))

print("FAISS database saved successfully!")
