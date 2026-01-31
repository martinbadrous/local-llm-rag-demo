# Local LLM with RAG (Retrieval Augmented Generation) – Windows Setup

This project demonstrates how to run an open-source Large Language Model (LLM) locally on a Windows machine using Ollama, and how to build a simple Retrieval Augmented Generation (RAG) pipeline that allows the model to answer questions based on your own documents.

The goal is to show a minimal, practical example of:

- Running a local LLM (no cloud, no API keys)
- Creating embeddings for documents
- Storing them in a vector database
- Retrieving relevant context
- Asking questions grounded in private data

---

## 🚀 Features

- Local inference using Ollama  
- Mistral LLM for text generation  
- mxbai-embed-large model for embeddings  
- ChromaDB as vector store  
- Simple Python script for RAG  
- Fully offline and privacy-preserving  

---

## 🧱 Architecture Overview

User Question
│
▼
Python Script (rag.py)
│
├── Loads document.txt
├── Splits text into chunks
├── Creates embeddings
├── Stores vectors in ChromaDB
│
▼
Relevant Chunks Retrieved
│
▼
Mistral LLM (via Ollama)
│
▼
Answer Returned to User

---

## 📦 Requirements

- Windows 10/11  
- Python 3.10+  
- Git  
- Ollama  
- Docker Desktop (optional, for Open WebUI)  

---

## 🔧 Installation

### Install Python libraries


---

### Install Ollama models


---

## ▶ Running the Project

Ensure these files exist:


Run:


You should see an answer printed in the terminal based on the contents of document.txt.

---

## 📄 Editing the Knowledge Source

Open document.txt and replace its contents with your own data:

- Company documentation  
- Policies  
- Manuals  
- Articles  
- Notes  

---

## 🧠 Example Query

Inside rag.py:


You can change the question to anything.

---

## 🌐 Optional: Chat Interface (Open WebUI)

Run:docker run -d --name open-webui -p 3000:3000 --add-host=host.docker.internal:host-gateway -v open-webui-data:/app/backend/data ghcr.io/open-webui/open-webui:main


Open:http://localhost:3000/

Connect Open WebUI to Ollama and choose model: mistral.

---

## 🔐 Why Local LLMs?

- Data never leaves the machine  
- Better privacy and compliance  
- Predictable costs  
- Works offline  
- Can be customized  

---

## 📌 Use Cases

- Internal document Q&A  
- Knowledge base assistant  
- Technical support chatbot  
- Contract analysis  
- Research assistant  

---

## 📁 Project Structure

local-llm-rag-demo/
├─ rag.py
├─ document.txt
└─ README.md

---

## 📜 License

MIT License

---

## 👤 Author

Martin Badrous

