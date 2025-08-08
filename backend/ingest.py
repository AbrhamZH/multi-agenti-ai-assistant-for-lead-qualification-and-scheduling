import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_pdf(pdf_path, persist_dir="db"):
    """
    Load, split, and store PDF documents in vector database
    """
    try:
        # Load PDF
        loader = PyPDFLoader(pdf_path)
        docs = loader.load()
        
        # Split documents into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000, 
            chunk_overlap=200,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        chunks = splitter.split_documents(docs)
        
        # Create or load vector store
        embeddings = OpenAIEmbeddings()
        
        # Check if vector store already exists
        if os.path.exists(persist_dir):
            vectordb = Chroma(
                persist_directory=persist_dir, 
                embedding_function=embeddings
            )
            # Add new documents to existing store
            vectordb.add_documents(chunks)
        else:
            vectordb = Chroma.from_documents(
                chunks,
                embedding=embeddings,
                persist_directory=persist_dir
            )
        
        vectordb.persist()
        print(f"✅ Successfully ingested {len(chunks)} chunks from {pdf_path}")
        return len(chunks)
        
    except Exception as e:
        print(f"❌ Error ingesting {pdf_path}: {str(e)}")
        return 0

def clear_vectorstore(persist_dir="db"):
    """
    Clear the vector store
    """
    if os.path.exists(persist_dir):
        import shutil
        shutil.rmtree(persist_dir)
        print(f"🗑️ Cleared vector store at {persist_dir}")

if __name__ == "__main__":
    # Example usage
    import sys
    if len(sys.argv) > 1:
        pdf_path = sys.argv[1]
        ingest_pdf(pdf_path)
    else:
        print("Usage: python ingest.py <pdf_path>") 