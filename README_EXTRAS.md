# 🚀 Level Up: Advanced Topics

Ready to take your local RAG system to the next level? This guide covers advanced techniques and deployment options.

---

## 🎯 Table of Contents

1. [Using Different Models](#using-different-models)
2. [Custom Modelfiles](#custom-modelfiles)
3. [Advanced RAG Techniques](#advanced-rag-techniques)
4. [Deployment Options](#deployment-options)
5. [Performance Optimization](#performance-optimization)

---

## 🤖 Using Different Models

### Available Llama Models

Ollama supports many models. Here are popular ones:

| Model | Size | RAM Needed | Speed | Quality |
|-------|------|------------|-------|---------|
| `llama3.2:1b` | 1GB | 4GB | ⚡⚡⚡ | ⭐⭐ |
| `llama3.2:3b` | 2GB | 8GB | ⚡⚡ | ⭐⭐⭐ |
| `llama3.2` | 2GB | 8GB | ⚡⚡ | ⭐⭐⭐⭐ |
| `llama3.1:8b` | 4.7GB | 16GB | ⚡ | ⭐⭐⭐⭐⭐ |
| `mistral` | 4.1GB | 16GB | ⚡⚡ | ⭐⭐⭐⭐ |
| `phi3` | 2.3GB | 8GB | ⚡⚡ | ⭐⭐⭐ |

### How to Switch Models

1. **Pull the model:**
   ```bash
   ollama pull mistral
   ```

2. **Update your Python files:**
   ```python
   Settings.llm = Ollama(model="mistral", request_timeout=60.0)
   ```

3. **Restart your application**

### Specialized Models

- **Code-focused:** `codellama:7b`
- **Math-focused:** `deepseek-math`
- **Uncensored:** `dolphin-mixtral`

---

## 🛠️ Custom Modelfiles

Modelfiles let you customize model behavior. Think of them as "Dockerfiles for AI models."

### Example: Create a "Friendly Tutor" Model

1. **Create a file named `Modelfile`:**

```modelfile
FROM llama3.2

# Set custom temperature (0 = focused, 1 = creative)
PARAMETER temperature 0.7

# Set system prompt
SYSTEM You are a friendly tutor helping students learn programming. Always:
- Explain concepts in simple terms
- Use analogies and examples
- Encourage questions
- Be patient and supportive
- Break down complex topics into steps
```

2. **Build the custom model:**
```bash
ollama create friendly-tutor -f Modelfile
```

3. **Use it in your code:**
```python
Settings.llm = Ollama(model="friendly-tutor", request_timeout=60.0)
```

### Example: Create a "Code Reviewer" Model

```modelfile
FROM codellama:7b

PARAMETER temperature 0.3

SYSTEM You are an experienced code reviewer. When analyzing code:
- Point out bugs and security issues
- Suggest performance improvements
- Recommend best practices
- Explain WHY changes are needed
- Be constructive and specific
```

---

## 🧠 Advanced RAG Techniques

### 1. Persistent Storage (Avoid Re-Indexing)

Save your index to disk to speed up subsequent runs:

```python
from llama_index.core import VectorStoreIndex, StorageContext, load_index_from_storage
import os

PERSIST_DIR = "./storage"

if os.path.exists(PERSIST_DIR):
    # Load existing index
    storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
    index = load_index_from_storage(storage_context)
    print("✅ Loaded existing index")
else:
    # Create new index
    documents = SimpleDirectoryReader("./data").load_data()
    index = VectorStoreIndex.from_documents(documents)
    index.storage_context.persist(persist_dir=PERSIST_DIR)
    print("✅ Created and saved new index")
```

### 2. Custom Chunk Sizes

Control how documents are split:

```python
from llama_index.core.node_parser import SimpleNodeParser

# Create parser with custom chunk size
node_parser = SimpleNodeParser.from_defaults(
    chunk_size=512,  # Default is 1024
    chunk_overlap=50  # Overlap between chunks
)

# Apply when creating index
index = VectorStoreIndex.from_documents(
    documents,
    node_parser=node_parser
)
```

### 3. Hybrid Search (Keyword + Semantic)

Combine traditional keyword search with vector search:

```python
from llama_index.core import VectorStoreIndex
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.query_engine import RetrieverQueryEngine

# Create retriever with custom settings
retriever = VectorIndexRetriever(
    index=index,
    similarity_top_k=5,  # Return top 5 most relevant chunks
)

# Create query engine
query_engine = RetrieverQueryEngine.from_args(
    retriever=retriever,
)
```

### 4. Metadata Filtering

Add metadata to filter documents:

```python
from llama_index.core import Document

documents = [
    Document(
        text="Python is great for beginners...",
        metadata={"category": "tutorial", "level": "beginner"}
    ),
    Document(
        text="Advanced async patterns in Python...",
        metadata={"category": "tutorial", "level": "advanced"}
    ),
]

index = VectorStoreIndex.from_documents(documents)

# Query with metadata filter
from llama_index.core.vector_stores import MetadataFilters, ExactMatchFilter

filters = MetadataFilters(
    filters=[ExactMatchFilter(key="level", value="beginner")]
)

query_engine = index.as_query_engine(filters=filters)
```

---

## 🌐 Deployment Options

### Option 1: Deploy to Hugging Face Spaces (Free!)

1. **Create a `app.py`** (just copy `3_rag_app.py`)

2. **Create a `packages.txt`** for system dependencies:
   ```
   build-essential
   ```

3. **Update `requirements.txt`** to include:
   ```
   llama-index-core
   llama-index-embeddings-huggingface
   llama-index-readers-file
   streamlit
   sentence-transformers
   torch
   ```

4. **Push to Hugging Face:**
   - Create account at [huggingface.co](https://huggingface.co)
   - Create new Space (choose "Streamlit")
   - Upload your files
   - Wait for build to complete

**Note:** Hugging Face Spaces don't support Ollama, so you'll need to switch to an API-based model or use HuggingFace's own models.

### Option 2: Docker Container

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Run the app
CMD ["streamlit", "run", "3_rag_app.py", "--server.address", "0.0.0.0"]
```

Build and run:
```bash
docker build -t local-rag .
docker run -p 8501:8501 local-rag
```

---

## ⚡ Performance Optimization

### 1. Use Quantized Models

Smaller, faster models with minimal quality loss:

```bash
# 4-bit quantized (smaller, faster)
ollama pull llama3.2:4b-q4_0

# 8-bit quantized (balanced)
ollama pull llama3.2:8b-q8_0
```

### 2. Batch Processing

Process multiple queries at once:

```python
questions = [
    "What is the main topic?",
    "Who are the key people?",
    "What are the conclusions?"
]

responses = [query_engine.query(q) for q in questions]
```

### 3. Caching with Redis

Cache expensive operations:

```bash
pip install redis
```

```python
import redis
import json

cache = redis.Redis(host='localhost', port=6379, db=0)

def cached_query(question):
    # Check cache
    cached = cache.get(question)
    if cached:
        return json.loads(cached)

    # Compute if not cached
    response = query_engine.query(question)
    cache.set(question, json.dumps(str(response)), ex=3600)  # 1 hour TTL
    return response
```

### 4. Asynchronous Processing

For the Streamlit app, use async to keep UI responsive:

```python
import asyncio

async def async_query(question):
    # Your query logic here
    return await query_engine.aquery(question)

# In Streamlit
response = asyncio.run(async_query(prompt))
```

---

## 🔬 Experiment Ideas

### 1. Multi-Document Chat
- Index different folders separately
- Let users switch between document collections

### 2. Chat History with Memory
- Store conversation history
- Reference previous questions in new queries

### 3. Document Comparison
- "What are the differences between doc1.pdf and doc2.pdf?"

### 4. Citation Tracking
- Show which document chunks were used for each answer

### 5. Voice Interface
- Add speech-to-text for questions
- Add text-to-speech for answers

---

## 📊 Monitoring & Debugging

### Enable LlamaIndex Logging

```python
import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)
logging.getLogger().addHandler(logging.StreamHandler(stream=sys.stdout))
```

### Track Token Usage

```python
from llama_index.core.callbacks import CallbackManager, TokenCountingHandler
import tiktoken

token_counter = TokenCountingHandler(
    tokenizer=tiktoken.encoding_for_model("gpt-3.5-turbo").encode
)

Settings.callback_manager = CallbackManager([token_counter])

# After queries
print(f"Tokens used: {token_counter.total_llm_token_count}")
```

---

## 🎓 Additional Resources

### Learning
- [LlamaIndex Full Tutorial](https://docs.llamaindex.ai/en/stable/getting_started/starter_example.html)
- [RAG Explained (Video)](https://www.youtube.com/watch?v=T-D1OfcDW1M)
- [Ollama Model Library](https://ollama.com/library)

### Communities
- [LlamaIndex Discord](https://discord.gg/dGcwcsnxhU)
- [r/LocalLLaMA](https://reddit.com/r/LocalLLaMA)
- [Ollama GitHub Discussions](https://github.com/ollama/ollama/discussions)

### Tools
- [AnythingLLM](https://anythingllm.com/) - Full RAG solution
- [PrivateGPT](https://github.com/imartinez/privateGPT) - Similar project
- [Langchain](https://www.langchain.com/) - Alternative to LlamaIndex

---

## 💡 Pro Tips

1. **Start small:** Test with one document before indexing 1000 PDFs
2. **Monitor RAM:** Large embeddings can use 4-8GB of RAM
3. **Version control:** Track your Modelfiles in git
4. **Experiment:** Try different models for different tasks
5. **Community:** Share your creations and learn from others

---

**Keep Building! 🚀**

Have questions? Open an issue on GitHub or ask in the LlamaIndex Discord!
