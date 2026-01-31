# 🤖 Local LLM with RAG (Retrieval Augmented Generation) – Windows Setup

This project demonstrates how to run an open-source Large Language Model (LLM) locally on Windows using **Ollama**. It features a streamlined **RAG pipeline**, allowing the model to provide grounded answers based on your private documents without ever sending data to the cloud.

---

## 🧱 Architecture Overview



1.  **Ingestion**: `document.txt` is loaded and split into manageable chunks.
2.  **Embedding**: Text chunks are converted into numerical vectors using `mxbai-embed-large`.
3.  **Storage**: Vectors are stored in **ChromaDB** (a local vector database).
4.  **Retrieval**: When a user asks a question, the most relevant chunks are fetched from the DB.
5.  **Generation**: The **Mistral** LLM uses the retrieved context to generate a factual response.

---

## 🚀 Features
- **Privacy First**: 100% offline; no API keys or cloud subscriptions required.
- **Local Inference**: Powered by Ollama for high-performance local LLM execution.
- **Vector Search**: Semantic retrieval using ChromaDB and LangChain.
- **Flexible Data**: Simply drop text into `document.txt` to update the knowledge base.

---

## 📦 Requirements
- **OS**: Windows 10/11
- **Python**: 3.10 or higher
- **Ollama**: [Download for Windows](https://ollama.com/download/windows)
- **Hardware**: 8GB RAM minimum (16GB+ & NVIDIA GPU recommended)

---

## 🔧 Installation

### 1. Install Python Libraries
Open PowerShell or Command Prompt and run:
bash
pip install langchain langchain-community chromadb ollama

2. Pull Ollama Models
Ensure the Ollama application is running in your system tray, then download the models:

Bash
ollama pull mistral
ollama pull mxbai-embed-large
▶️ Running the Project
Prepare Data: Ensure document.txt exists in the folder with your private information.

Execute: Run the Python script:

Bash
python rag.py
Result: The script will print an answer to the terminal based strictly on your local file content.

🌐 Optional: Chat Interface (Open WebUI)
For a ChatGPT-style interface instead of a terminal, run this via Docker:

Bash
docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main
Then visit: http://localhost:3000/

🛠 Troubleshooting
Slow Performance: Check if Ollama is using your GPU. If using CPU, response times will be slower.

404 Errors: Ensure Ollama is running and that you successfully performed the ollama pull commands.

Database Errors: If you change embedding models, delete the chroma folder to reset the database.

📁 Project Structure
Plaintext
local-llm-rag-demo/
├─ rag.py           # The RAG logic (LangChain/ChromaDB)
├─ document.txt     # Your private knowledge base
└─ README.md        # Documentation
Author: Martin Badrous

License: MIT
