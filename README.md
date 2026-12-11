# 🤖 AI Document Knowledge Assistant

An AI-powered PDF chatbot built using **Generative AI, Retrieval-Augmented Generation (RAG), FAISS, and Google Gemini**.

Upload your PDF documents and ask questions in natural language. The assistant retrieves relevant information from your documents and generates contextual answers.

## 🚀 Live Demo

**[👉 Try AI Document Assistant](https://ai-document-assistant-d3fc4udup8ztsgefisxpct.streamlit.app/)**

## ✨ Features

- Upload and process PDF documents.
- Extract and split PDF text into chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve document embeddings using FAISS.
- Ask questions using natural language.
- Generate contextual answers using Google Gemini.
- Display relevant source references.

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- LangChain concepts / RAG architecture
- Sentence Transformers
- FAISS
- PyMuPDF
- NumPy

## 🧠 How It Works

1. Upload a PDF document.
2. Extract text from the PDF.
3. Split text into smaller chunks.
4. Convert chunks into vector embeddings.
5. Store embeddings in FAISS.
6. Retrieve relevant chunks based on the user's question.
7. Send the retrieved context to Gemini.
8. Generate an answer based on the document.

## 📂 Project Structure

```text
AI-Document-Assistant/
├── app.py
├── rag.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/mahadevsrinathgoud/AI-Document-Assistant.git
cd AI-Document-Assistant
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
OLLAMA_MODEL=qwen2.5:3b
```

Run the application:

```bash
streamlit run app.py
```

## 🔐 API Key Security

Never commit your Gemini API key to GitHub. Store it in your local `.env` file or Streamlit Cloud Secrets.

## 🌐 Deployment

Deployed using Streamlit Community Cloud.

**Live Application:** https://ai-document-assistant-d3fc4udup8ztsgefisxpct.streamlit.app/

## 👨‍💻 Author

**Mahadev Srinath Goud**

- GitHub: [mahadevsrinathgoud](https://github.com/mahadevsrinathgoud)

---

⭐ If you find this project useful, consider giving the repository a star!
