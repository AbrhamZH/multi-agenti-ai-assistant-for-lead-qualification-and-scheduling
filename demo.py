#!/usr/bin/env python3
"""
Demo script for PDF Q&A Assistant
Shows how to use the system programmatically
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append('backend')

from ingest import ingest_pdf
from qa_chain import QAChain
from persona_agent import PersonaAgent, get_all_personas

def demo_personas():
    """Demo the different personas"""
    print("🎭 Persona Demo")
    print("=" * 50)
    
    personas = get_all_personas()
    for persona_key in personas:
        agent = PersonaAgent(persona_key)
        info = agent.get_persona_info()
        print(f"{info['icon']} {info['name']}: {info['description']}")
    
    print()

def demo_qa_chain():
    """Demo the QA chain functionality"""
    print("🔍 QA Chain Demo")
    print("=" * 50)
    
    # Check if vector store exists
    from vectorstore import get_vectorstore_info
    vector_info = get_vectorstore_info()
    
    if not vector_info["exists"]:
        print("⚠️ No documents indexed yet.")
        print("To test the QA chain, you need to:")
        print("1. Upload some PDFs through the Streamlit app")
        print("2. Or use the ingest.py script directly")
        print()
        return
    
    print(f"✅ Found {vector_info['document_count']} documents in database")
    
    # Initialize QA chain
    qa_chain = QAChain()
    chain_info = qa_chain.get_chain_info()
    print(f"🤖 Model: {chain_info['model']}")
    print(f"🔗 Chain initialized: {chain_info['initialized']}")
    print()
    
    # Test questions
    test_questions = [
        "What is this document about?",
        "What are the main points?",
        "Are there any important deadlines?"
    ]
    
    for question in test_questions:
        print(f"❓ Question: {question}")
        result = qa_chain.ask(question)
        if result["error"]:
            print(f"❌ Error: {result['answer']}")
        else:
            print(f"💡 Answer: {result['answer'][:200]}...")
        print()

def demo_ingestion():
    """Demo document ingestion"""
    print("📄 Document Ingestion Demo")
    print("=" * 50)
    
    # Check for sample PDFs in data directory
    data_dir = Path("data")
    pdf_files = list(data_dir.glob("*.pdf"))
    
    if not pdf_files:
        print("📁 No PDF files found in data/ directory")
        print("To test ingestion:")
        print("1. Place some PDF files in the data/ directory")
        print("2. Run this demo again")
        print()
        return
    
    print(f"📚 Found {len(pdf_files)} PDF files:")
    for pdf_file in pdf_files:
        print(f"  - {pdf_file.name}")
    
    print("\n🔄 Processing documents...")
    total_chunks = 0
    for pdf_file in pdf_files:
        chunks = ingest_pdf(str(pdf_file))
        total_chunks += chunks
        print(f"  ✅ {pdf_file.name}: {chunks} chunks")
    
    print(f"\n🎉 Total chunks processed: {total_chunks}")
    print()

def main():
    """Run the demo"""
    print("🚀 PDF Q&A Assistant Demo")
    print("=" * 60)
    print()
    
    # Demo personas
    demo_personas()
    
    # Demo ingestion
    demo_ingestion()
    
    # Demo QA chain
    demo_qa_chain()
    
    print("🎯 Demo Complete!")
    print("\nTo run the full application:")
    print("streamlit run app.py")
    print("\nTo test the setup:")
    print("python test_setup.py")

if __name__ == "__main__":
    main() 