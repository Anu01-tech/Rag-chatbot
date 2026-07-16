from typing import Dict, Any
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from app.config import settings
from app.document_processor import DocumentProcessor

class RAGEngine:
    def __init__(self):
        # Ollama models (free, local)
        self.embeddings = OllamaEmbeddings(model=settings.EMBEDDING_MODEL)
        self.llm = ChatOllama(model=settings.LLM_MODEL, temperature=settings.TEMPERATURE)
        self.vectorstore = None
        self.processor = DocumentProcessor(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP
        )
    
    def add_document(self, text: str, metadata: Dict[str, Any] = None):
        chunks = self.processor.process_text(text, metadata)
        
        if self.vectorstore is None:
            self.vectorstore = Chroma.from_documents(
                documents=chunks,
                embedding=self.embeddings,
                persist_directory=settings.CHROMA_PERSIST_DIRECTORY
            )
        else:
            self.vectorstore.add_documents(chunks)
        
        self.vectorstore.persist()
        return len(chunks)
    
    def query(self, question: str) -> Dict[str, Any]:
        if not self.vectorstore:
            raise ValueError("No documents loaded. Please add a document first.")
        
        docs = self.vectorstore.similarity_search(question, k=settings.TOP_K)
        
        if not docs:
            return {
                "answer": "I couldn't find any relevant information.",
                "source_documents": []
            }
        
        context = "\n\n".join([doc.page_content for doc in docs])
        
        template = """
        You are a helpful assistant that answers questions based on the provided context.
        
        Context:
        {context}
        
        Question: {question}
        
        Provide a clear, accurate answer based only on the context above.
        If the context doesn't contain the answer, say "I don't have enough information."
        Answer:"""
        
        prompt = PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
        
        formatted_prompt = prompt.format(context=context, question=question)
        answer = self.llm.invoke(formatted_prompt).content
        
        return {
            "answer": answer,
            "source_documents": docs
        }