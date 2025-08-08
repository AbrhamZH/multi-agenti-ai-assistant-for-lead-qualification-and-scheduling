import os
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

def load_vectorstore(persist_dir="db"):
    """
    Load the existing vector store
    """
    if not os.path.exists(persist_dir):
        raise FileNotFoundError(f"Vector store not found at {persist_dir}. Please ingest documents first.")
    
    embeddings = OpenAIEmbeddings()
    return Chroma(
        persist_directory=persist_dir, 
        embedding_function=embeddings
    )

def get_vectorstore_info(persist_dir="db"):
    """
    Get information about the vector store
    """
    try:
        vectordb = load_vectorstore(persist_dir)
        collection = vectordb._collection
        count = collection.count()
        return {
            "document_count": count,
            "exists": True,
            "persist_directory": persist_dir
        }
    except Exception as e:
        return {
            "document_count": 0,
            "exists": False,
            "error": str(e),
            "persist_directory": persist_dir
        }

def search_documents(query, k=5, persist_dir="db"):
    """
    Search for relevant documents
    """
    vectordb = load_vectorstore(persist_dir)
    return vectordb.similarity_search(query, k=k)

if __name__ == "__main__":
    # Test vector store
    try:
        info = get_vectorstore_info()
        print(f"Vector store info: {info}")
    except Exception as e:
        print(f"Error: {e}") 