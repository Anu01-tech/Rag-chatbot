# 🤖 RAG Chatbot

A production-ready RAG (Retrieval-Augmented Generation) chatbot built with LangChain, Ollama, and Streamlit.

## 🌟 Features

- 📄 Document upload (TXT, PDF, DOCX)
- 🧠 RAG with local LLM (Ollama)
- 💾 Vector storage with ChromaDB
- 💬 Interactive chat interface
- 📖 Source citations
- 🎨 Dark/Light theme support

## 🛠️ Tech Stack

- **LLM:** Ollama (Llama 3.2)
- **Embeddings:** all-minilm
- **Vector DB:** ChromaDB
- **Framework:** LangChain
- **Frontend:** Streamlit

## 📋 Prerequisites

- Python 3.10+
- Ollama installed
- 8GB+ RAM recommended

## 🚀 Quick Start

### 1. Clone the repository
\`\`\`bash
git clone https://github.com/yourusername/rag-chatbot.git
cd rag-chatbot
\`\`\`

### 2. Create virtual environment
\`\`\`bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
\`\`\`

### 3. Install dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Install Ollama and pull models
\`\`\`bash
ollama pull llama3.2
ollama pull all-minilm
\`\`\`

### 5. Run the app
\`\`\`bash
streamlit run streamlit_app.py
\`\`\`

## 📁 Project Structure

\`\`\`
rag-chatbot/
├── app/
│   ├── config.py
│   ├── document_processor.py
│   └── rag_engine.py
├── data/
│   └── chroma_db/
├── streamlit_app.py
├── test_rag.py
├── requirements.txt
└── README.md
\`\`\`

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a PR.

## 📄 License

MIT

## 🙏 Acknowledgments

- [LangChain](https://github.com/langchain-ai/langchain)
- [Ollama](https://github.com/ollama/ollama)
- [Streamlit](https://github.com/streamlit/streamlit)