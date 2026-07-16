from app.rag_engine import RAGEngine

def main():
    print("🚀 Testing RAG Engine")
    print("=" * 50)
    
    engine = RAGEngine()
    
    sample_text = """
    Artificial Intelligence (AI) is the simulation of human intelligence in machines.
    There are three types of AI: Narrow AI, General AI, and Superintelligence.
    Machine Learning is a subset of AI that enables systems to learn from data.
    Deep Learning uses neural networks with multiple layers.
    """
    
    print("📄 Adding document...")
    chunk_count = engine.add_document(sample_text, {"source": "sample"})
    print(f"✅ Added {chunk_count} chunks")
    
    questions = [
        "What are the types of AI?",
        "What is Machine Learning?",
    ]
    
    print("\n" + "=" * 50)
    print("💬 Testing Questions")
    print("=" * 50)
    
    for question in questions:
        print(f"\n❓ Question: {question}")
        try:
            result = engine.query(question)
            print(f"🤖 Answer: {result['answer']}")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()