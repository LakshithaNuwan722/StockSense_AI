# agent-engine/rag/retriever.py
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def get_retriever():
    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )
    
    vectorstore = Chroma(
        persist_directory="./chroma_db",
        embedding_function=embeddings
    )
    
    return vectorstore.as_retriever(search_kwargs={"k": 3})

def retrieve_context(query: str):
    retriever = get_retriever()
    
    # Updated method (new LangChain version)
    docs = retriever.invoke(query)
    
    return "\n".join([doc.page_content for doc in docs])