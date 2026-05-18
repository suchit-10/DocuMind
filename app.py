import streamlit as st
import os
from pdf_processor import extract_text, create_chunks
from embeddings import get_embeddings
from vector_store import save_chunks, search_chunks
from llm import get_answer

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #0f1117; }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #161b22;
        border-right: 1px solid #30363d;
    }
    
    /* Chat messages */
    [data-testid="stChatMessage"] {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 4px 8px;
        margin-bottom: 8px;
    }
    
    /* Input box */
    [data-testid="stChatInput"] textarea {
        background-color: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 12px !important;
        color: #e6edf3 !important;
    }
    
    /* Success/info boxes */
    .stAlert { border-radius: 10px; }
    
    /* Upload area */
    [data-testid="stFileUploader"] {
        background-color: #161b22;
        border: 1px dashed #30363d;
        border-radius: 12px;
        padding: 10px;
    }

    /* Hide streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    .title-text {
        font-size: 28px;
        font-weight: 700;
        color: #e6edf3;
    }
    .subtitle-text {
        font-size: 14px;
        color: #8b949e;
        margin-top: -10px;
    }
    .stat-box {
        background-color: #21262d;
        border: 1px solid #30363d;
        border-radius: 10px;
        padding: 12px 16px;
        text-align: center;
    }
    .stat-number { font-size: 22px; font-weight: 700; color: #58a6ff; }
    .stat-label { font-size: 12px; color: #8b949e; }
</style>
""", unsafe_allow_html=True)

os.makedirs("uploads", exist_ok=True)

# ── Sidebar ──────────────────────────────────────────────
with st.sidebar:
    st.markdown('<p class="title-text"> DocuMind AI</p>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle-text">Intelligent Document Assistant</p>', unsafe_allow_html=True)
    st.divider()

    uploaded_file = st.file_uploader("Upload File", type=["pdf", "docx", "xlsx", "csv"],
                                     label_visibility="collapsed",
                                     help="Upload PDF, Word, Excel or CSV")
    
    if uploaded_file:
        if "processed_pdf" not in st.session_state or st.session_state.processed_pdf != uploaded_file.name:
            pdf_path = f"uploads/{uploaded_file.name}"
            with open(pdf_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            with st.spinner("Processing document..."):
                text = extract_text(pdf_path)
                chunks = create_chunks(text)
                embeddings = get_embeddings(chunks)
                save_chunks(chunks, embeddings)

            st.session_state.processed_pdf = uploaded_file.name
            st.session_state.chunks_count = len(chunks)
            st.session_state.messages = []

        st.success(f"✅ **{uploaded_file.name}**")
        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{st.session_state.chunks_count}</div>
                <div class="stat-label">Chunks</div>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="stat-box">
                <div class="stat-number">{len(st.session_state.get('messages', [])) // 2}</div>
                <div class="stat-label">Queries</div>
            </div>""", unsafe_allow_html=True)

        st.divider()
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    else:
        st.info("👆 Upload a PDF to get started")

# ── Main Area ─────────────────────────────────────────────
if not uploaded_file:
    st.markdown("""
    <div style="text-align:center; padding: 80px 20px;">
        <div style="font-size:64px">🧠</div>
        <h1 style="color:#e6edf3; font-size:36px; margin-top:16px">DocuMind AI</h1>
        <p style="color:#8b949e; font-size:18px">Upload a PDF from the sidebar and start asking questions</p>
        <br>
        <div style="display:flex; justify-content:center; gap:40px; color:#8b949e; font-size:14px">
            <div>📄 PDF, Word, Excel, CSV</div>
            <div>⚡ Fast semantic search</div>
            <div>🤖 AI-powered answers</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
else:
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    if not st.session_state.messages:
        st.markdown("""
        <div style="text-align:center; padding:40px; color:#8b949e;">
            <p style="font-size:16px">Document loaded! Ask anything about it 👇</p>
        </div>
        """, unsafe_allow_html=True)

    # Chat input
    if question := st.chat_input("Ask anything about your document..."):
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing document..."):
                query_embedding = get_embeddings([question])[0]
                relevant_chunks = search_chunks(query_embedding)
                answer = get_answer(question, relevant_chunks)
            st.write(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})
