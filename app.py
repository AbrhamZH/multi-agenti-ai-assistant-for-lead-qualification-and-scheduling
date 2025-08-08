import streamlit as st
import os
import tempfile
from pathlib import Path
import sys

# Add backend to path
sys.path.append('backend')

from ingest import ingest_pdf, clear_vectorstore
from qa_chain import QAChain, get_qa_chain
from persona_agent import PersonaAgent, get_all_personas
from vectorstore import get_vectorstore_info

# Page configuration
st.set_page_config(
    page_title="PDF Q&A Assistant with Personas",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .persona-card {
        padding: 1rem;
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        margin: 0.5rem 0;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .chat-message {
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .stButton > button {
        width: 100%;
        border-radius: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'current_persona' not in st.session_state:
    st.session_state.current_persona = "contract_lawyer"
if 'uploaded_files' not in st.session_state:
    st.session_state.uploaded_files = []

def main():
    # Header
    st.markdown('<h1 class="main-header">📄 PDF Q&A Assistant with Personas</h1>', unsafe_allow_html=True)
    st.markdown("### Upload documents and chat with them like domain experts!")
    
    # Sidebar for controls
    with st.sidebar:
        st.header("🎭 Persona Selection")
        
        # Persona selection
        personas = get_all_personas()
        persona_names = [PersonaAgent(p).get_persona_info()["name"] for p in personas]
        selected_persona_name = st.selectbox(
            "Choose your expert persona:",
            persona_names,
            index=0
        )
        
        # Update current persona
        for p in personas:
            if PersonaAgent(p).get_persona_info()["name"] == selected_persona_name:
                st.session_state.current_persona = p
                break
        
        # Display current persona info
        persona_agent = PersonaAgent(st.session_state.current_persona)
        persona_info = persona_agent.get_persona_info()
        
        st.markdown(f"""
        <div class="persona-card">
            <h3>{persona_info['icon']} {persona_info['name']}</h3>
            <p>{persona_info['description']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.header("📁 Document Management")
        
        # File upload
        uploaded_files = st.file_uploader(
            "Upload PDF files",
            type=['pdf'],
            accept_multiple_files=True,
            help="Upload one or more PDF files to analyze"
        )
        
        if uploaded_files:
            st.session_state.uploaded_files = uploaded_files
            
            if st.button("🚀 Process Documents", type="primary"):
                process_documents(uploaded_files)
        
        # Vector store info
        st.header("📊 Database Status")
        vector_info = get_vectorstore_info()
        if vector_info["exists"]:
            st.success(f"✅ {vector_info['document_count']} documents indexed")
        else:
            st.warning("⚠️ No documents indexed yet")
        
        # Clear database option
        if st.button("🗑️ Clear Database"):
            clear_vectorstore()
            st.rerun()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("💬 Chat with Your Documents")
        
        # Chat interface
        if st.session_state.chat_history:
            st.markdown("### Conversation History")
            for i, (question, answer) in enumerate(st.session_state.chat_history):
                # User message
                st.markdown(f"""
                <div class="chat-message user-message">
                    <strong>You:</strong> {question}
                </div>
                """, unsafe_allow_html=True)
                
                # Assistant message
                st.markdown(f"""
                <div class="chat-message assistant-message">
                    <strong>{persona_info['name']}:</strong> {answer}
                </div>
                """, unsafe_allow_html=True)
        
        # Question input
        question = st.text_input(
            "Ask a question about your documents:",
            placeholder="e.g., What are the key terms in this contract?",
            key="question_input"
        )
        
        col_btn1, col_btn2 = st.columns([1, 1])
        with col_btn1:
            if st.button("🤔 Ask Question", type="primary"):
                if question.strip():
                    ask_question(question, persona_agent)
        
        with col_btn2:
            if st.button("🗑️ Clear Chat"):
                st.session_state.chat_history = []
                st.rerun()
    
    with col2:
        st.header("📋 Quick Actions")
        
        # Sample questions
        st.subheader("💡 Sample Questions")
        sample_questions = [
            "What is this document about?",
            "What are the main points?",
            "Are there any important deadlines?",
            "What are the key terms and conditions?",
            "Are there any risks or concerns?",
            "What actions are required?"
        ]
        
        for q in sample_questions:
            if st.button(q, key=f"sample_{q}"):
                st.session_state.question_input = q
                ask_question(q, persona_agent)

def process_documents(uploaded_files):
    """Process uploaded PDF documents"""
    with st.spinner("🔄 Processing documents..."):
        temp_dir = Path("temp_uploads")
        temp_dir.mkdir(exist_ok=True)
        
        total_chunks = 0
        for uploaded_file in uploaded_files:
            # Save uploaded file temporarily
            temp_path = temp_dir / uploaded_file.name
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getvalue())
            
            # Ingest the PDF
            chunks = ingest_pdf(str(temp_path))
            total_chunks += chunks
            
            # Clean up temp file
            temp_path.unlink()
        
        # Clean up temp directory
        if temp_dir.exists():
            temp_dir.rmdir()
        
        st.success(f"✅ Successfully processed {len(uploaded_files)} documents ({total_chunks} chunks)")
        
        # Reinitialize QA chain with new documents
        get_qa_chain()._initialize_chain()

def ask_question(question, persona_agent):
    """Ask a question using the current persona"""
    if not question.strip():
        return
    
    with st.spinner(f"🤔 {persona_agent.get_persona_info()['name']} is thinking..."):
        # Get QA chain
        qa_chain = get_qa_chain()
        
        # Get response
        result = qa_chain.ask(question, st.session_state.chat_history)
        
        if result["error"]:
            st.error(f"Error: {result['answer']}")
        else:
            # Add to chat history
            st.session_state.chat_history.append((question, result["answer"]))
            st.rerun()

if __name__ == "__main__":
    main() 