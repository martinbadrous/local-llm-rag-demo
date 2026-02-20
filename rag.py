"""Simple local RAG demo with Ollama + Chroma.

Usage examples:
  python rag.py build --source document.txt
  python rag.py ask "What is this document about?"
  python rag.py chat
"""

from __future__ import annotations

import argparse
from pathlib import Path
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama
from langchain_text_splitters import RecursiveCharacterTextSplitter

DEFAULT_SOURCE = "document.txt"
DEFAULT_DB_DIR = "chroma_db"
DEFAULT_EMBED_MODEL = "mxbai-embed-large"
DEFAULT_LLM_MODEL = "phi3"


def load_and_split(source_path: str, chunk_size: int, chunk_overlap: int):
    """Load text data and split it into retrievable chunks."""
    path = Path(source_path)
    if not path.exists():
        raise FileNotFoundError(f"Source file not found: {source_path}")

    loader = TextLoader(str(path), encoding="utf-8")
    documents = loader.load()
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(documents)


def build_vectorstore(
    source_path: str,
    db_dir: str,
    embed_model: str,
    chunk_size: int,
    chunk_overlap: int,
) -> Chroma:
    """Create (or overwrite) a Chroma vector store from source text."""
    print(f"Loading source: {source_path}")
    chunks = load_and_split(source_path, chunk_size, chunk_overlap)
    print(f"Prepared {len(chunks)} chunks")

    embeddings = OllamaEmbeddings(model=embed_model)
    print(f"Building vector store at: {db_dir}")
    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_dir,
    )


def open_vectorstore(db_dir: str, embed_model: str) -> Chroma:
    """Open an existing Chroma vector store."""
    db_path = Path(db_dir)
    if not db_path.exists():
        raise FileNotFoundError(
            f"Vector store not found: {db_dir}. Run 'python rag.py build' first."
        )

    embeddings = OllamaEmbeddings(model=embed_model)
    return Chroma(persist_directory=db_dir, embedding_function=embeddings)


def answer_question(
    question: str,
    vectorstore: Chroma,
    llm_model: str,
    top_k: int,
) -> str:
    """Retrieve context and answer with an Ollama LLM."""
    llm = Ollama(model=llm_model)
    retriever = vectorstore.as_retriever(search_kwargs={"k": top_k})
    relevant_chunks = retriever.invoke(question)

    context = "\n\n".join(chunk.page_content for chunk in relevant_chunks)
    prompt = f"""Use the following context to answer the question.
If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}

Answer:"""
    return llm.invoke(prompt)


def run_chat(vectorstore: Chroma, llm_model: str, top_k: int) -> None:
    """Run an interactive terminal Q&A session."""
    print("Type your questions (type 'quit' to exit):")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"quit", "exit"}:
            print("Goodbye!")
            return
        if not question:
            continue

        answer = answer_question(question, vectorstore, llm_model, top_k)
        print(f"Assistant: {answer}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Local RAG demo using Ollama + Chroma")
    parser.add_argument("--db-dir", default=DEFAULT_DB_DIR, help="Chroma persistence directory")
    parser.add_argument("--embed-model", default=DEFAULT_EMBED_MODEL, help="Ollama embedding model")
    parser.add_argument("--llm-model", default=DEFAULT_LLM_MODEL, help="Ollama chat model")
    parser.add_argument("--top-k", default=3, type=int, help="Number of chunks to retrieve")

    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="Build vector database from source text")
    build.add_argument("--source", default=DEFAULT_SOURCE, help="Path to text file")
    build.add_argument("--chunk-size", default=500, type=int)
    build.add_argument("--chunk-overlap", default=50, type=int)

    ask = subparsers.add_parser("ask", help="Ask one question")
    ask.add_argument("question", help="Question to answer")

    subparsers.add_parser("chat", help="Run interactive Q&A loop")

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.command == "build":
        build_vectorstore(
            source_path=args.source,
            db_dir=args.db_dir,
            embed_model=args.embed_model,
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap,
        )
        print("Vector store ready.")
        return

    vectorstore = open_vectorstore(db_dir=args.db_dir, embed_model=args.embed_model)

    if args.command == "ask":
        answer = answer_question(
            question=args.question,
            vectorstore=vectorstore,
            llm_model=args.llm_model,
            top_k=args.top_k,
        )
        print(answer)
        return

    if args.command == "chat":
        run_chat(vectorstore=vectorstore, llm_model=args.llm_model, top_k=args.top_k)


if __name__ == "__main__":
    main()
