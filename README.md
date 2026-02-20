# 🤖 Local LLM RAG Demo (Ollama + Chroma + LangChain)

A clean, practical starter project for running **Retrieval-Augmented Generation (RAG)** fully on your machine.

This repo lets you:
- 📄 ingest a local text file,
- 🧠 build embeddings with Ollama,
- 🗂️ store vectors in Chroma,
- 💬 ask grounded questions against that document.

🔒 No cloud APIs required.

---

## 🌟 Why this project

If you want to learn RAG without deploying infrastructure, this is a minimal working setup:
- **Simple data source**: one local `document.txt`
- **Simple runtime**: one Python script (`rag.py`)
- **Local models**: served by Ollama
- **Portable workflow**: build once, query many times

---

## 🏗️ Architecture

1. **Load**: Read the source text file.
2. **Chunk**: Split into overlapping segments for better retrieval.
3. **Embed**: Convert chunks to vectors with an embedding model (`mxbai-embed-large` by default).
4. **Store**: Persist vectors in Chroma (`./chroma_db`).
5. **Retrieve + Generate**: Fetch top-k relevant chunks and answer with a local LLM (`phi3` by default).

---

## 📁 Project structure

```text
local-llm-rag-demo/
├── rag.py         # CLI app: build index, ask one question, or chat interactively
├── document.txt   # Example knowledge base
└── README.md      # Documentation
```

---

## ✅ Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/download)
- Enough RAM for your chosen models (8GB minimum, 16GB+ recommended)

---

## ⚙️ Setup

### 1) 📦 Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2) 🧲 Pull local Ollama models

```bash
ollama pull mxbai-embed-large
ollama pull phi3
```

> 🔁 You can swap models later via CLI flags.

---

## 🚀 Usage

### Step A — 🏗️ Build the vector database

```bash
python rag.py build --source document.txt
```

Optional tuning:

```bash
python rag.py build \
  --source document.txt \
  --chunk-size 600 \
  --chunk-overlap 80 \
  --embed-model mxbai-embed-large \
  --db-dir chroma_db
```

### Step B — ❓ Ask one question

```bash
python rag.py ask "What is this document about?"
```

### Step C — 💬 Start interactive chat

```bash
python rag.py chat
```

Type `quit` or `exit` to stop.

---

## 🧭 Full CLI reference

```bash
python rag.py --help
python rag.py build --help
python rag.py ask --help
```

Global flags:
- `--db-dir` (default: `chroma_db`)
- `--embed-model` (default: `mxbai-embed-large`)
- `--llm-model` (default: `phi3`)
- `--top-k` (default: `3`)

Subcommands:
- `build` → create/update index from source text
- `ask` → one-shot question answering
- `chat` → interactive Q&A loop

---

## 🛠️ Troubleshooting

- **Model not found**: run `ollama pull <model-name>`.
- **Connection errors to Ollama**: ensure Ollama is running locally.
- **Bad/old retrieval results**: rebuild index after source changes:
  ```bash
  rm -rf chroma_db
  python rag.py build --source document.txt
  ```
- **Slow answers**: use smaller models or lower `--top-k`.

---

## 🎯 Practical tuning tips

- Increase `--chunk-size` for broader context per chunk.
- Increase `--chunk-overlap` to reduce boundary information loss.
- Increase `--top-k` for recall; decrease for faster responses.
- Try stronger LLMs if answers are too brief, but expect slower inference.

---

## 📜 License

MIT
