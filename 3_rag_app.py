"""
Phase 3: RAG Streamlit Web Application
This creates an interactive chat interface for your local documents.
Run with: streamlit run 3_rag_app.py
"""

import streamlit as st
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# Page configuration
st.set_page_config(
    page_title="Local RAG Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Local RAG Chatbot")
st.caption("Privacy-first AI that runs entirely on your laptop")

# Initialize the RAG system (cached to avoid reloading)
@st.cache_resource
def initialize_rag():
    """Initialize the RAG system with Ollama and HuggingFace embeddings."""
    # Configure LLM
    Settings.llm = Ollama(model="llama3.2", request_timeout=60.0)

    # Configure embeddings
    Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-m3")

    # Load documents
    documents = SimpleDirectoryReader("./data").load_data()

    # Create index
    index = VectorStoreIndex.from_documents(documents)

    # Return query engine
    return index.as_query_engine(), len(documents)

# Initialize the system
with st.spinner("🔄 Loading AI models and indexing documents..."):
    query_engine, doc_count = initialize_rag()

st.success(f"✅ Ready! Indexed {doc_count} document(s) from ./data folder")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask a question about your documents..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            response = query_engine.query(prompt)
            st.markdown(str(response))

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": str(response)})

# Sidebar with instructions
with st.sidebar:
    st.header("📚 How to Use")
    st.markdown("""
    1. Add PDF or TXT files to the `./data` folder
    2. Restart the app to index new documents
    3. Ask questions about your documents!

    **Example Questions:**
    - What is this document about?
    - Summarize the key points
    - What does it say about [topic]?
    """)

    st.divider()

    st.header("🔒 Privacy")
    st.markdown("""
    - 100% local (no internet needed)
    - Your data never leaves your laptop
    - No API keys required
    """)

    if st.button("🗑️ Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
