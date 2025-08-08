# 📄 PDF Q&A Assistant with Persona Customization

**Talk to your documents like they're domain experts!**

A powerful PDF document analysis tool that combines LangChain, OpenAI, and persona-driven conversation to provide expert-level insights from your documents.

## ✨ Features

### 🎭 Expert Personas
- **Contract Lawyer** ⚖️ - Legal analysis with precise terminology
- **Medical Doctor** 👨‍⚕️ - Medical document interpretation with patient-focused explanations
- **Product Manager** 📊 - Business-focused analysis with strategic insights
- **Financial Advisor** 💰 - Financial document analysis with risk assessment
- **Educator** 📚 - Educational explanations that break down complex concepts

### 🔧 Core Functionality
- **Multi-PDF Upload** - Process multiple documents simultaneously
- **Smart Document Indexing** - Chroma vector database for efficient retrieval
- **Conversational Q&A** - Natural language questions with context-aware responses
- **Source Tracking** - See which parts of documents inform responses
- **Beautiful UI** - Modern Streamlit interface with intuitive design

### 🛠️ Technical Stack
- **LangChain** - Conversational retrieval chains
- **OpenAI GPT-4o** - Advanced language model
- **ChromaDB** - Vector database for document storage
- **Streamlit** - Web interface
- **PyPDF** - PDF document processing

## 🚀 Quick Start

### 1. Clone and Setup
```bash
git clone https://github.com/yourusername/pdf-qa-assistant
cd pdf-qa-assistant
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Environment Setup
```bash
# Copy environment template
cp env_example.txt .env

# Edit .env with your API keys
nano .env
```

Add your OpenAI API key:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## 📖 Usage Guide

### Step 1: Upload Documents
1. Use the sidebar to upload one or more PDF files
2. Click "🚀 Process Documents" to index them
3. Wait for the processing to complete

### Step 2: Choose Your Expert
Select from available personas:
- **Contract Lawyer** for legal documents
- **Medical Doctor** for healthcare documents
- **Product Manager** for business documents
- **Financial Advisor** for financial documents
- **Educator** for educational content

### Step 3: Ask Questions
- Type natural language questions
- Use sample questions for inspiration
- Get expert-level responses based on your documents

## 🎯 Example Use Cases

### Legal Documents
```
Q: "What are the termination conditions in this contract?"
A: [Contract Lawyer persona explains legal implications]
```

### Medical Reports
```
Q: "What does this diagnosis mean for the patient?"
A: [Medical Doctor persona explains in patient-friendly terms]
```

### Business Plans
```
Q: "What are the key market opportunities?"
A: [Product Manager persona provides strategic insights]
```

## 🏗️ Project Structure

```
pdf-qa-assistant/
├── app.py                 # Main Streamlit application
├── backend/
│   ├── ingest.py         # PDF processing and chunking
│   ├── vectorstore.py    # ChromaDB vector store management
│   ├── qa_chain.py       # LangChain conversational retrieval
│   └── persona_agent.py  # Persona system and expert roles
├── data/                 # Sample PDFs (optional)
├── requirements.txt      # Python dependencies
├── env_example.txt      # Environment variables template
└── README.md           # This file
```

## 🔧 Configuration

### Environment Variables
- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `LOVABLE_API_KEY` - For future Lovable.dev integration (optional)

### Customizing Personas
Edit `backend/persona_agent.py` to add new personas or modify existing ones:

```python
PERSONAS = {
    "your_persona": {
        "name": "Your Expert",
        "description": "Description of expertise",
        "system_prompt": "Detailed system prompt...",
        "icon": "🎯",
        "color": "#FF6B6B"
    }
}
```

## 🚀 Deployment

### Local Development
```bash
streamlit run app.py
```

### Production Deployment
1. Set up environment variables
2. Install dependencies
3. Use Streamlit Cloud or similar platform
4. Configure for production use

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- **LangChain** for the conversational retrieval framework
- **OpenAI** for the GPT-4o language model
- **Streamlit** for the beautiful web interface
- **ChromaDB** for vector storage

## 🔮 Future Enhancements

- [ ] **Lovable.dev Integration** - Dynamic persona management
- [ ] **LangGraph Support** - Multi-step reasoning flows
- [ ] **Document Summarization** - Automatic document summaries
- [ ] **Export Features** - Save conversations and insights
- [ ] **Advanced Analytics** - Document insights and metrics
- [ ] **Multi-language Support** - International document processing

## 📞 Support

For questions, issues, or contributions:
- Open an issue on GitHub
- Check the documentation
- Review the code examples

---

**Built with ❤️ using LangChain, OpenAI, and Streamlit** 