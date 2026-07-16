import streamlit as st
from app.rag_engine import RAGEngine

# ============================================
# CUSTOM CSS - DARK THEME WITH ALL WHITE TEXT
# ============================================
st.markdown("""
<style>
    /* === FORCE ALL TEXT TO WHITE === */
    * {
        color: #FFFFFF !important;
    }
    
    /* === MAIN BACKGROUND - DARK === */
    .stApp {
        background-color: #1A1A2E !important;
    }
    
    .main .block-container {
        background-color: #1A1A2E !important;
    }
    
    /* === SIDEBAR - DARKER === */
    .css-1d391kg, .st-emotion-cache-1d391kg, .stSidebar {
        background-color: #16213E !important;
    }
    
    /* === ALL TEXT ELEMENTS - WHITE === */
    .stMarkdown, .stMarkdown p, .stMarkdown div, .stMarkdown span,
    .stText, .stText p, .stText div,
    .stAlert, .stAlert p, .stAlert div,
    .stSuccess, .stSuccess p, .stSuccess div,
    .stInfo, .stInfo p, .stInfo div,
    .stWarning, .stWarning p, .stWarning div,
    .stError, .stError p, .stError div,
    .stTitle, .stTitle p,
    .stHeader, .stHeader p,
    .stSubheader, .stSubheader p {
        color: #FFFFFF !important;
    }
    
    /* === HEADERS === */
    h1, h2, h3, h4, h5, h6 {
        color: #FFFFFF !important;
    }
    
    /* === LABELS === */
    label, .stLabel, .stSelectbox label, .stFileUploader label {
        color: #FFFFFF !important;
    }
    
    /* === CHAT MESSAGES === */
    .stChatMessage {
        color: #FFFFFF !important;
        background-color: rgba(255, 255, 255, 0.05) !important;
    }
    .stChatMessage p {
        color: #FFFFFF !important;
    }
    .stChatMessage .stMarkdown {
        color: #FFFFFF !important;
    }
    
    /* User message */
    .stChatMessage[data-testid="chat-message-user"] {
        background-color: #2D3561 !important;
        color: #FFFFFF !important;
    }
    
    /* Assistant message */
    .stChatMessage[data-testid="chat-message-assistant"] {
        background-color: #1A1A2E !important;
        color: #FFFFFF !important;
    }
    
    /* === INPUTS === */
    .stTextInput input, .stTextArea textarea,
    .stChatInputContainer input, .stChatInputContainer textarea {
        color: #FFFFFF !important;
        background-color: #2D3561 !important;
        border-color: #4A5A8A !important;
    }
    
    .stChatInputContainer {
        background-color: #16213E !important;
    }
    
    /* === BUTTONS === */
    .stButton button {
        color: #FFFFFF !important;
        background-color: #4A5A8A !important;
        border-color: #6B7FB5 !important;
    }
    .stButton button:hover {
        background-color: #5A6A9A !important;
    }
    
    /* === EXPANDER === */
    .streamlit-expanderHeader {
        color: #FFFFFF !important;
        background-color: #2D3561 !important;
    }
    .streamlit-expanderContent {
        color: #FFFFFF !important;
        background-color: #1A1A2E !important;
    }
    
    /* === FILE UPLOADER === */
    .stFileUploader {
        color: #FFFFFF !important;
    }
    .stFileUploader label {
        color: #FFFFFF !important;
    }
    .stFileUploader .st-bv {
        background-color: #2D3561 !important;
    }
    
    /* === SOURCE BOXES === */
    .source-box {
        color: #FFFFFF !important;
        background-color: #2D3561 !important;
        padding: 0.5rem !important;
        border-radius: 5px !important;
        margin: 0.3rem 0 !important;
        border-left: 4px solid #6B7FB5 !important;
    }
    .source-box strong, .source-box b, .source-box span {
        color: #FFFFFF !important;
    }
    
    /* === ALERTS === */
    .stAlert {
        color: #FFFFFF !important;
        background-color: #2D3561 !important;
    }
    .stAlert p {
        color: #FFFFFF !important;
    }
    .stSuccess {
        background-color: #1B4A3A !important;
    }
    .stInfo {
        background-color: #1A3A5A !important;
    }
    .stError {
        background-color: #5A1A1A !important;
    }
    
    /* === SIDEBAR TEXT === */
    .sidebar-content, .sidebar-content p, .sidebar-content div {
        color: #FFFFFF !important;
    }
    
    /* === METRICS === */
    .stMetric label, .stMetric .stMetricValue {
        color: #FFFFFF !important;
    }
    
    /* === TABS === */
    .stTabs [data-baseweb="tab"] {
        color: #FFFFFF !important;
    }
    
    /* === DIVIDERS === */
    hr {
        border-color: #4A5A8A !important;
    }
</style>
""", unsafe_allow_html=True)
# ============================================

st.set_page_config(
    page_title="RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 RAG Document Q&A Assistant")
st.markdown("Upload documents and ask questions about them!")

# Initialize RAG Engine
@st.cache_resource
def get_engine():
    return RAGEngine()

engine = get_engine()

# Sidebar
with st.sidebar:
    st.header("📄 Document Upload")
    
    uploaded_file = st.file_uploader(
        "Choose a text file",
        type=['txt', 'pdf', 'docx'],
        help="Upload a text document to ask questions about"
    )
    
    if uploaded_file:
        try:
            text = uploaded_file.read().decode('utf-8')
        except:
            text = "Error reading file"
        
        st.success(f"✅ File loaded: {uploaded_file.name}")
        st.text(f"📊 Size: {len(text)} characters")
        
        if st.button("📤 Process Document", type="primary"):
            with st.spinner("Processing document..."):
                chunk_count = engine.add_document(text, {"source": uploaded_file.name})
                st.success(f"✅ Added {chunk_count} chunks from {uploaded_file.name}")
                st.rerun()
    
    st.markdown("---")
    
    if engine.vectorstore:
        st.success("✅ Document loaded and ready!")
    else:
        st.info("📌 Upload a document to get started")
    
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

# Main chat area
st.markdown("---")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                result = engine.query(prompt)
                st.markdown(f'<div style="color: #FFFFFF !important;">{result["answer"]}</div>', unsafe_allow_html=True)
                
                if result.get("source_documents"):
                    with st.expander("📖 View Sources"):
                        for i, doc in enumerate(result["source_documents"][:3], 1):
                            st.markdown(f"""
                            <div style="color:#FFFFFF !important; background:#2D3561; padding:0.5rem; border-radius:5px; margin:0.3rem 0; border-left:4px solid #6B7FB5;">
                                <strong style="color:#FFFFFF !important;">Source {i}:</strong><br>
                                <span style="color:#FFFFFF !important;">{doc.page_content[:300]}...</span>
                            </div>
                            """, unsafe_allow_html=True)
                
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": result["answer"]
                })
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Please upload a document first!")