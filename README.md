# 🤖 Local LLM with RAG (Retrieval Augmented Generation) – Windows Setup

Run an open-source Large Language Model (LLM) locally on Windows using **Ollama**. This project features a streamlined **RAG pipeline** that provides grounded answers based on your private documents—100% offline, no cloud required.

---

## 🧱 Architecture Overview

1. **Ingestion**: `document.txt` is loaded and split into manageable chunks
2. **Embedding**: Text chunks are converted into numerical vectors using `mxbai-embed-large`
3. **Storage**: Vectors are stored in **ChromaDB** (a local vector database)
4. **Retrieval**: When you ask a question, the most relevant chunks are fetched from the database
5. **Generation**: The **Mistral** LLM uses the retrieved context to generate a factual response

---

## 🚀 Features

- **Privacy First**: 100% offline; no API keys or cloud subscriptions required
- **Local Inference**: Powered by Ollama for high-performance local LLM execution
- **Vector Search**: Semantic retrieval using ChromaDB and LangChain
- **Flexible Data**: Simply drop text into `document.txt` to update the knowledge base

---

## 📦 Requirements

- **OS**: Windows 10/11
- **Python**: 3.10 or higher
- **Ollama**: [Download for Windows](https://ollama.com/download/windows)
- **Hardware**: 8GB RAM minimum (16GB+ RAM & NVIDIA GPU recommended)

---

## 🔧 Installation & Setup

### 1. Install Python Libraries

Open PowerShell or Command Prompt and run:

```bash
pip install langchain langchain-community chromadb ollama
```

### 2. Pull Ollama Models

Ensure the Ollama application is running in your system tray, then download the required models:

```bash
ollama pull mistral
ollama pull mxbai-embed-large
```

---

## ▶️ Running the Project

1. **Prepare Data**: Ensure `document.txt` exists in the project folder with your private information
2. **Execute**: Run the Python script:

```bash
python rag.py
```

3. **Result**: The script will print an answer to the terminal based strictly on your local file content

---

## 🌐 Optional: Chat Interface (Open WebUI)

For a ChatGPT-style interface instead of a terminal, run this via Docker:

```bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
```

Then visit: **http://localhost:3000/**

---

## 🛠 Troubleshooting

- **Slow Performance**: Check if Ollama is using your GPU. CPU-only mode will be significantly slower
- **404 Errors**: Ensure Ollama is running and that you successfully executed the `ollama pull` commands
- **Database Errors**: If you change embedding models, delete the `chroma` folder to reset the database

---

## 📁 Project Structure

```
local-llm-rag-demo/
├── rag.py           # The RAG logic (LangChain/ChromaDB)
├── document.txt     # Your private knowledge base
└── README.md        # Documentation
```

---

## 📝 License

MIT License

---

## 👨‍💻 Author

**Martin Badrous**
