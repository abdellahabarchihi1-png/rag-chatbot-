from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import GPT4AllEmbeddings
from langchain_community.vectorstores import Chroma
import os

# Directory with PDFs
pdf_dir = "data"

all_docs = []
for file in os.listdir(pdf_dir):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join(pdf_dir, file))
        docs = loader.load()
        all_docs.extend(docs)

# Split docs into chunks
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
chunks = splitter.split_documents(all_docs)

# Create embeddings using GPT4All
embeddings = GPT4AllEmbeddings()

# Store in Chroma DB
db = Chroma.from_documents(chunks, embeddings, persist_directory="chroma_db")
db.persist()
print("✅ Chroma DB created with", len(chunks), "chunks.")
