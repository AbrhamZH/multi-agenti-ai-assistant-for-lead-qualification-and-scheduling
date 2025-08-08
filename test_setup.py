#!/usr/bin/env python3
"""
Test script to verify PDF Q&A Assistant setup
"""

import sys
import os
from pathlib import Path

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        import streamlit
        print("✅ Streamlit imported successfully")
    except ImportError as e:
        print(f"❌ Streamlit import failed: {e}")
        return False
    
    try:
        import langchain
        print("✅ LangChain imported successfully")
    except ImportError as e:
        print(f"❌ LangChain import failed: {e}")
        return False
    
    try:
        import chromadb
        print("✅ ChromaDB imported successfully")
    except ImportError as e:
        print(f"❌ ChromaDB import failed: {e}")
        return False
    
    try:
        import openai
        print("✅ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ OpenAI import failed: {e}")
        return False
    
    return True

def test_backend_modules():
    """Test if backend modules can be imported"""
    print("\n🔍 Testing backend modules...")
    
    # Add backend to path
    sys.path.append('backend')
    
    try:
        from ingest import ingest_pdf
        print("✅ ingest.py imported successfully")
    except ImportError as e:
        print(f"❌ ingest.py import failed: {e}")
        return False
    
    try:
        from vectorstore import load_vectorstore
        print("✅ vectorstore.py imported successfully")
    except ImportError as e:
        print(f"❌ vectorstore.py import failed: {e}")
        return False
    
    try:
        from qa_chain import QAChain
        print("✅ qa_chain.py imported successfully")
    except ImportError as e:
        print(f"❌ qa_chain.py import failed: {e}")
        return False
    
    try:
        from persona_agent import PersonaAgent
        print("✅ persona_agent.py imported successfully")
    except ImportError as e:
        print(f"❌ persona_agent.py import failed: {e}")
        return False
    
    return True

def test_environment():
    """Test environment variables"""
    print("\n🔍 Testing environment...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    openai_key = os.getenv('OPENAI_API_KEY')
    if openai_key:
        print("✅ OPENAI_API_KEY found")
    else:
        print("⚠️ OPENAI_API_KEY not found - you'll need to set this")
    
    return True

def test_file_structure():
    """Test if all required files exist"""
    print("\n🔍 Testing file structure...")
    
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'backend/ingest.py',
        'backend/vectorstore.py',
        'backend/qa_chain.py',
        'backend/persona_agent.py',
        'data/README.md'
    ]
    
    missing_files = []
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path} exists")
        else:
            print(f"❌ {file_path} missing")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n⚠️ Missing files: {missing_files}")
        return False
    
    return True

def main():
    """Run all tests"""
    print("🚀 PDF Q&A Assistant Setup Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_backend_modules,
        test_environment,
        test_file_structure
    ]
    
    all_passed = True
    for test in tests:
        if not test():
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Set your OPENAI_API_KEY in .env file")
        print("2. Run: streamlit run app.py")
        print("3. Upload some PDFs and start chatting!")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Check file structure")
        print("3. Set environment variables")

if __name__ == "__main__":
    main() 