# 🤖 Local RAG Workshop

**A privacy-first AI chatbot that runs entirely on your laptop**

Build your own intelligent assistant that answers questions about your documents - no internet required, no API keys, completely free!

---

## 🎯 What You'll Build

By the end of this workshop, you'll have:
- ✅ A working AI chatbot running 100% locally
- ✅ A system that can read and understand your PDFs and text files
- ✅ A beautiful web interface to chat with your documents
- ✅ Complete data privacy (nothing leaves your laptop)

---

## 📋 Prerequisites

Before you start, you need:
- **Python 3.10 or higher** ([Download here](https://www.python.org/downloads/))
- **At least 8GB of RAM** (16GB recommended)
- **5GB of free disk space**
- **Basic terminal/command line knowledge**

---

## 🚀 Step-by-Step Setup Guide

### Step 1: Install Ollama

Ollama lets you run large language models locally on your computer.

#### For macOS:
```bash
brew install ollama
```

Or download from [ollama.com](https://ollama.com)

#### For Linux:
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

#### For Windows:
Download the installer from [ollama.com](https://ollama.com)

### Step 2: Download the AI Model

Open a terminal and run:
```bash
ollama run llama3.2
```

**⏳ This will download ~2GB.** Wait for it to finish.

When you see a prompt like `>>>`, type `/bye` to exit.

✅ **Ollama is now ready!**

---

### Step 3: Clone This Repository

```bash
git clone <your-repo-url>
cd local-rag-workshop
```

Or download the ZIP file and extract it.

---

### Step 4: Create a Python Virtual Environment

A virtual environment keeps your project dependencies isolated.

#### On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

#### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

You should see `(venv)` at the start of your terminal prompt.

---

### Step 5: Install Python Dependencies

```bash
pip install -r requirements.txt
```

**⏳ This may take 2-5 minutes.** It's downloading:
- LlamaIndex (the RAG framework)
- Ollama connector
- Embedding models
- Streamlit (for the web UI)

---

## 🎓 Workshop Phases

### Phase 1: Hello World (5 minutes)

Test that Ollama is working:

```bash
python 1_hello_world.py
```

**Expected output:**
```
🤖 Asking Llama 3.2 for a programming joke...

Why do programmers prefer dark mode? Because light attracts bugs! 🐛
```

✅ **If you see a joke, you're good to go!**

❌ **Troubleshooting:**
- If you get `Connection refused`, make sure Ollama is running:
  ```bash
  ollama serve
  ```
  Then try again in a new terminal.

---

### Phase 2: RAG Console (15 minutes)

Now let's make the AI read documents!

**What is RAG?**
RAG = Retrieval-Augmented Generation. It means:
1. Split your documents into chunks
2. Convert chunks into "embeddings" (mathematical representations)
3. When you ask a question, find relevant chunks
4. Send those chunks to the AI for a smart answer

**Run it:**
```bash
python 2_rag_console.py
```

**Expected output:**
```
⚙️  Setting up Ollama with llama3.2...
⚙️  Setting up embeddings with BAAI/bge-m3...
📂 Loading documents from ./data folder...
✅ Loaded 1 document(s)
🔍 Creating vector index...
✅ Index created successfully!

💬 Querying: 'What is the main summary of this document?'

🤖 Response:
This document is a Hackathon Survival Guide that provides advice on...
```

**What's happening:**
- The script reads `data/dummy.txt`
- Converts it into a searchable index
- Asks a question about the content
- Gets an intelligent answer!

---

### Phase 3: Web Interface (20 minutes)

Launch the beautiful Streamlit app:

```bash
streamlit run 3_rag_app.py
```

**Your browser will open automatically** at `http://localhost:8501`

**Try asking:**
- "What is this document about?"
- "What are the golden rules mentioned?"
- "Summarize the key points"

---

## 📁 Add Your Own Documents

1. Put your PDF or TXT files in the `data/` folder:
   ```
   data/
   ├── my_resume.pdf
   ├── meeting_notes.txt
   └── research_paper.pdf
   ```

2. Restart the Streamlit app (Ctrl+C, then `streamlit run 3_rag_app.py`)

3. Ask questions about YOUR documents!

---

## 🐛 Common Issues & Solutions

### Issue: "Connection refused" error
**Solution:** Start Ollama in a separate terminal:
```bash
ollama serve
```

### Issue: "Model not found"
**Solution:** Pull the model again:
```bash
ollama pull llama3.2
```

### Issue: "Out of memory" error
**Solution:** Close other applications or use a smaller model:
```bash
ollama pull llama3.2:1b
```
Then update the model name in the Python files.

### Issue: Slow performance
**Solution:** The first run downloads embedding models (~1GB). Subsequent runs are much faster!

---

## 🎓 What You Learned

- ✅ How to run AI models locally (Ollama)
- ✅ What RAG is and why it's powerful
- ✅ How to build a document Q&A system
- ✅ How to create a web UI with Streamlit
- ✅ Privacy-preserving AI techniques

---

## 🚀 Next Steps

Want to level up? Check out [`README_EXTRAS.md`](./README_EXTRAS.md) for:
- Using different AI models
- Deploying to Hugging Face Spaces
- Advanced RAG techniques
- Building custom Modelfiles

---

## 📚 Resources

- [LlamaIndex Documentation](https://docs.llamaindex.ai/)
- [Ollama Documentation](https://github.com/ollama/ollama)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

## 🤝 Contributing

Found a bug? Have a suggestion? Open an issue or submit a pull request!

---

## 📝 License

MIT License - feel free to use this for learning, teaching, or building cool stuff!

---

**Happy Building! 🎉**
