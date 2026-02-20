# 🤖 Local LLM RAG Demo

> Build a fully local Retrieval-Augmented Generation (RAG) pipeline with **Ollama + Chroma + LangChain**.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](#-prerequisites)
[![Ollama](https://img.shields.io/badge/LLM-Ollama-black.svg)](https://ollama.com)
[![Vector%20DB](https://img.shields.io/badge/Vector%20DB-Chroma-6f42c1.svg)](https://www.trychroma.com)

---

## ✨ What this repo gives you

- 📄 Load private local text (`document.txt`)
- ✂️ Split content into retrieval-friendly chunks
- 🧠 Create embeddings with Ollama (`mxbai-embed-large`)
- 🗂️ Store vectors in local Chroma (`./chroma_db`)
- 💬 Ask grounded questions with a local LLM (`phi3`)
- 🔒 Stay fully offline (no cloud API keys required)

---

## ⚡ Quickstart (2–3 minutes)

### 1) 📦 Install dependencies

```bash
pip install -r requirements.txt
```

### 2) 🧲 Pull models in Ollama

```bash
ollama pull mxbai-embed-large
ollama pull phi3
```

### 3) 🏗️ Build your index

```bash
python rag.py build --source document.txt
```

### 4) ❓ Ask a question

```bash
python rag.py ask "What is this document about?"
```

### 5) 💬 Optional interactive chat

```bash
python rag.py chat
```

Type `quit` or `exit` to stop.

---

## 🏗️ How it works (RAG flow)

1. **Load** → Read your source text.
2. **Chunk** → Create overlapping chunks for better recall.
3. **Embed** → Convert chunks into vectors.
4. **Store** → Persist vectors in Chroma.
5. **Retrieve + Generate** → Pull top-k chunks and answer with LLM.

---

## 🧭 CLI reference

```bash
python rag.py --help
python rag.py build --help
python rag.py ask --help
```

### Global options

| Flag | Default | Description |
|---|---|---|
| `--db-dir` | `chroma_db` | Chroma persistence directory |
| `--embed-model` | `mxbai-embed-large` | Ollama embedding model |
| `--llm-model` | `phi3` | Ollama generation model |
| `--top-k` | `3` | Number of chunks retrieved |

### Subcommands

- `build` 🏗️ → build/update vector index from a source file
- `ask` ❓ → answer one question from the indexed data
- `chat` 💬 → start interactive Q&A loop

```bash
python rag.py build \
  --source document.txt \
  --chunk-size 600 \
  --chunk-overlap 80 \
  --embed-model mxbai-embed-large \
  --db-dir chroma_db
```

### Step B — Ask one question

## 🎛️ Tuning examples

### Bigger chunks + more overlap

```bash
python rag.py build \
  --source document.txt \
  --chunk-size 700 \
  --chunk-overlap 120
```

### More retrieval context

```bash
python rag.py --top-k 5 ask "Summarize the key topics"
```

### Switch models

```bash
python rag.py --embed-model mxbai-embed-large --llm-model phi3 ask "Explain this document"
```

---

## 🛠️ Troubleshooting

- **Model not found** → run `ollama pull <model-name>`.
- **Cannot connect to Ollama** → ensure Ollama is running locally.
- **Stale retrieval results** → rebuild index after changing source data:
  ```bash
  rm -rf chroma_db
  python rag.py build --source document.txt
  ```
- **Answers are slow** → use a smaller LLM or reduce `--top-k`.

---

## 📁 Project structure

```text
local-llm-rag-demo/
├── rag.py           # CLI app (build / ask / chat)
├── document.txt     # Example source document
├── requirements.txt # Python dependencies
└── README.md        # This guide
```

---

## ✅ Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com/download)
- 8GB RAM minimum (16GB+ recommended)

---

## 📜 License

MIT
