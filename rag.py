
import os
import fitz
import faiss
import numpy as np
import requests

from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)


# ==========================================
# 2. LOAD EMBEDDING MODEL
# ==========================================

print("Loading embedding model...")

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")


# ==========================================
# 3. PROCESS PDF
# ==========================================

def process_pdf(pdf_file):

    print("Processing PDF...")

    pdf = fitz.open(
        stream=pdf_file,
        filetype="pdf"
    )

    chunks = []

    # Extract text from every page
    for page_number, page in enumerate(pdf):

        text = page.get_text()

        chunk_size = 1000
        overlap = 150

        start = 0

        while start < len(text):

            chunk_text = text[start:start + chunk_size]

            if chunk_text.strip():

                chunks.append({
                    "text": chunk_text,
                    "page": page_number + 1
                })

            start += chunk_size - overlap

    pdf.close()

    if not chunks:

        raise ValueError(
            "No readable text found in this PDF."
        )

    print(f"Created {len(chunks)} chunks.")

    # Generate embeddings
    texts = [
        chunk["text"] for chunk in chunks
    ]

    embeddings = embedding_model.encode(
        texts,
        convert_to_numpy=True
    )

    embeddings = np.asarray(
        embeddings,
        dtype="float32"
    )

    # Create FAISS vector database
    index = faiss.IndexFlatL2(
        embeddings.shape[1]
    )

    index.add(embeddings)

    print("FAISS vector database created!")

    return index, chunks


# ==========================================
# 4. RETRIEVE RELEVANT DOCUMENTS
# ==========================================

def retrieve_documents(question, index, chunks):

    print("Searching relevant information...")

    # Convert question into embedding
    query_embedding = embedding_model.encode(
        [question],
        convert_to_numpy=True
    ).astype("float32")

    # Search FAISS
    distances, indices = index.search(
        query_embedding,
        k=min(4, len(chunks))
    )

    retrieved_chunks = []

    for i in indices[0]:

        if i >= 0:

            retrieved_chunks.append(
                chunks[i]
            )

    return retrieved_chunks


# ==========================================
# 5. GENERATE AI ANSWER
# ==========================================

def answer_question(
    question,
    index,
    chunks,
    provider,
    api_key="",
    ollama_model=None
):

    # Retrieve relevant document chunks
    retrieved_chunks = retrieve_documents(
        question,
        index,
        chunks
    )

    if not retrieved_chunks:

        return (
            "I could not find relevant information "
            "in the uploaded document.",
            []
        )

    # Prepare document context
    context = ""

    for chunk in retrieved_chunks:

        context += (
            f"\nPage {chunk['page']}:\n"
            f"{chunk['text']}\n"
        )

    # RAG prompt
    prompt = f"""
You are an intelligent AI Document Assistant.

Answer the user's question using ONLY the
provided document context.

Instructions:
1. Give clear and accurate answers.
2. Do not invent information.
3. If the answer is unavailable in the document,
   clearly say that you could not find it.
4. Keep answers easy to understand.
5. Use only the retrieved document information.
6. Mention page numbers when useful.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # ======================================
    # GOOGLE GEMINI
    # ======================================

    if provider == "Gemini":

        selected_api_key = (
            api_key or GEMINI_API_KEY
        )

        if not selected_api_key:

            raise ValueError(
                "Please provide your Gemini API key."
            )

        client = genai.Client(
            api_key=selected_api_key
        )

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        answer = response.text

        if not answer:

            raise ValueError(
                "Gemini returned an empty response."
            )

    # ======================================
    # OLLAMA LOCAL MODEL
    # ======================================

    elif provider == "Ollama":

        selected_model = (
            ollama_model or OLLAMA_MODEL
        )

        response = requests.post(
            "http://localhost:11434/api/chat",

            json={
                "model": selected_model,

                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                "stream": False
            },

            timeout=180
        )

        response.raise_for_status()

        answer = response.json()[
            "message"
        ]["content"]

    else:

        raise ValueError(
            "Invalid AI provider selected."
        )

    return answer, retrieved_chunks
