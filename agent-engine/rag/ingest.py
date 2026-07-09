# agent-engine/rag/ingest.py
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.document_loaders import DirectoryLoader
import os

def ingest_docs(folder_path: str = "./docs"):
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    
    loader = DirectoryLoader(folder_path, glob="**/*.txt")
    docs = loader.load()
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500, 
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)
    
    Chroma.from_documents(
        chunks, 
        embeddings,
        persist_directory="./chroma_db"
    )
    
    print(f"Indexed {len(chunks)} chunks from {len(docs)} documents")

if __name__ == "__main__":
    ingest_docs("./docs")