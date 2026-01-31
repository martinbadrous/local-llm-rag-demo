from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_community.llms import Ollama

# STEP 1: Load the document
print("Loading document...")
loader = TextLoader("document.txt", encoding="utf-8")
documents = loader.load()
print(f"Document loaded. {len(documents[0].page_content)} characters")

# STEP 2: Cut it into small pieces
print("Splitting into chunks...")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(documents)
print(f"Split into {len(chunks)} chunks")

# STEP 3: Convert chunks into numbers and save them
print("Creating embeddings...")
embeddings = OllamaEmbeddings(model="mxbai-embed-large")
vectorstore = Chroma.from_documents(chunks, embeddings, persist_directory="./chroma_db")
print("Database saved")

# STEP 4: Connect everything together
print("Setting up question-answering...")
llm = Ollama(model="phi3")
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# STEP 5: Ask a question
# This does what RetrievalQA did, but without the old import:
# 1. Takes your question
# 2. Searches the database for relevant chunks
# 3. Sends those chunks + your question to phi3
# 4. phi3 writes an answer

def ask_question(question):
    # Retrieve relevant chunks
    relevant_chunks = retriever.invoke(question)
    
    # Build the context from retrieved chunks
    context = "\n\n".join([chunk.page_content for chunk in relevant_chunks])
    
    # Build the prompt
    prompt = f"""Use the following context to answer the question. 
If the answer is not in the context, say you don't know.

Context:
{context}

Question: {question}

Answer:"""
    
    # Send to phi3
    answer = llm.invoke(prompt)
    return answer

print("\n" + "="*50)
question = "What is this document about?"
print(f"Question: {question}\n")
answer = ask_question(question)
print(f"Answer: {answer}")
print("="*50)

# Uncomment these lines to ask multiple questions:
# print("\nType your questions (type 'quit' to exit):")
# while True:
#     question = input("\nYou: ")
#     if question.lower() == "quit":
#         break
#     answer = ask_question(question)
#     print(f"Answer: {answer}")