"""
Phase 2: RAG Console Application
This script demonstrates Retrieval-Augmented Generation (RAG) using local documents.
It loads documents from the ./data folder and answers questions about them.
"""

from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

# Configure the LLM (Language Model)
print("⚙️  Setting up Ollama with llama3.2...")
Settings.llm = Ollama(model="llama3.2", request_timeout=60.0)

# Configure the embedding model (converts text to vectors for semantic search)
print("⚙️  Setting up embeddings with BAAI/bge-m3...")
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-m3")

# Load documents from the data folder
print("📂 Loading documents from ./data folder...")
documents = SimpleDirectoryReader("./data").load_data()
print(f"✅ Loaded {len(documents)} document(s)")

# Create a vector index from the documents
print("🔍 Creating vector index (this may take a moment on first run)...")
index = VectorStoreIndex.from_documents(documents)
print("✅ Index created successfully!")

# Create a query engine
query_engine = index.as_query_engine()

# Ask a question
print("\n💬 Querying: 'What is the main summary of this document?'\n")
response = query_engine.query("What is the main summary of this document?")

# Print the response
print("🤖 Response:")
print(response)
