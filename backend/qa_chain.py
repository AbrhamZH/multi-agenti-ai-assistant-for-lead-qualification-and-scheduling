from langchain.chains import ConversationalRetrievalChain
from langchain_openai import ChatOpenAI
from vectorstore import load_vectorstore
from dotenv import load_dotenv

load_dotenv()

class QAChain:
    def __init__(self, persist_dir="db"):
        self.persist_dir = persist_dir
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,
            max_tokens=1000
        )
        self.retriever = None
        self.qa_chain = None
        self._initialize_chain()
    
    def _initialize_chain(self):
        """Initialize the QA chain with vector store"""
        try:
            vectordb = load_vectorstore(self.persist_dir)
            self.retriever = vectordb.as_retriever(
                search_type="similarity",
                search_kwargs={"k": 5}
            )
            
            self.qa_chain = ConversationalRetrievalChain.from_llm(
                llm=self.llm,
                retriever=self.retriever,
                return_source_documents=True,
                verbose=False
            )
        except Exception as e:
            print(f"❌ Error initializing QA chain: {e}")
            self.qa_chain = None
    
    def ask(self, question, chat_history=None):
        """
        Ask a question and get response with sources
        """
        if chat_history is None:
            chat_history = []
        
        if not self.qa_chain:
            return {
                "answer": "❌ No documents loaded. Please upload and ingest PDFs first.",
                "source_documents": [],
                "error": "QA chain not initialized"
            }
        
        try:
            result = self.qa_chain({
                "question": question,
                "chat_history": chat_history
            })
            
            return {
                "answer": result["answer"],
                "source_documents": result.get("source_documents", []),
                "error": None
            }
        except Exception as e:
            return {
                "answer": f"❌ Error processing question: {str(e)}",
                "source_documents": [],
                "error": str(e)
            }
    
    def get_chain_info(self):
        """Get information about the QA chain"""
        return {
            "initialized": self.qa_chain is not None,
            "model": self.llm.model_name if self.llm else None,
            "retriever_k": 5
        }

# Global instance for easy access
qa_chain_instance = None

def get_qa_chain(persist_dir="db"):
    """Get or create QA chain instance"""
    global qa_chain_instance
    if qa_chain_instance is None:
        qa_chain_instance = QAChain(persist_dir)
    return qa_chain_instance

def ask_question(question, chat_history=None, persist_dir="db"):
    """Convenience function to ask a question"""
    chain = get_qa_chain(persist_dir)
    return chain.ask(question, chat_history)

if __name__ == "__main__":
    # Test QA chain
    chain = QAChain()
    result = chain.ask("What is this document about?")
    print(f"Answer: {result['answer']}") 