\# 🤖 AI Document Knowledge Assistant



An AI-powered document question-answering application that allows users to upload PDF documents and ask questions using Natural Language. Built using \*\*Generative AI, Retrieval-Augmented Generation (RAG), Sentence Transformers, and FAISS\*\*.



The application extracts information from uploaded PDFs, retrieves relevant document sections, and generates contextual answers using Google Gemini or a locally hosted Ollama model.



\## 🚀 Features



\- \*\*PDF Upload:\*\* Upload PDF documents directly through the application.

\- \*\*Text Extraction:\*\* Extract text from PDF pages using PyMuPDF.

\- \*\*Text Chunking:\*\* Divide documents into smaller chunks for efficient retrieval.

\- \*\*Text Embeddings:\*\* Generate semantic embeddings using Sentence Transformers.

\- \*\*Vector Database:\*\* Store and search document embeddings using FAISS.

\- \*\*Semantic Search:\*\* Retrieve relevant document sections based on user questions.

\- \*\*AI-Powered Answers:\*\* Generate contextual responses using Google Gemini or Ollama.

\- \*\*Source References:\*\* Display the relevant PDF page numbers and retrieved text.

\- \*\*Interactive Chat Interface:\*\* Ask multiple questions about uploaded documents.



\## 🛠️ Technologies Used



| Technology | Purpose |

|---|---|

| Python | Backend programming |

| Streamlit | Web application interface |

| Google Gemini API | Cloud-based AI responses |

| Ollama | Local LLM integration |

| Sentence Transformers | Text embeddings |

| FAISS | Vector similarity search |

| PyMuPDF | PDF text extraction |

| NumPy | Numerical operations |



\## 🧠 RAG Architecture



The application follows a Retrieval-Augmented Generation pipeline.



1\. \*\*Document Upload:\*\* User uploads a PDF.

2\. \*\*Text Extraction:\*\* Extract document content using PyMuPDF.

3\. \*\*Text Chunking:\*\* Split extracted content into smaller chunks.

4\. \*\*Embedding Generation:\*\* Convert chunks into numerical vectors using Sentence Transformers.

5\. \*\*Vector Storage:\*\* Store embeddings in a FAISS index.

6\. \*\*Semantic Retrieval:\*\* Convert the user's question into an embedding and retrieve relevant chunks.

7\. \*\*Context Preparation:\*\* Pass retrieved document content to the language model.

8\. \*\*Answer Generation:\*\* Gemini or Ollama generates an answer using the retrieved context.

9\. \*\*Source Display:\*\* Show relevant document pages to the user.



\## 📂 Project Structure



```text

AI-Document-Assistant/

│

├── app.py

├── rag.py

├── requirements.txt

├── README.md

├── .env

├── .gitignore

│

└── uploads/

```



\## ⚙️ Installation and Setup



\### 1. Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



```bash

cd AI-Document-Assistant

```



\### 2. Create a Virtual Environment



```bash

python -m venv venv

```



Activate it on Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure Environment Variables



Create a `.env` file in the project root:



```env

GEMINI\_API\_KEY=your\_gemini\_api\_key

GEMINI\_MODEL=gemini-3.5-flash-lite

OLLAMA\_MODEL=qwen2.5:3b

```



Get your Gemini API key:



https://aistudio.google.com/apikey



\*\*Important:\*\* Never upload your API key or `.env` file to GitHub.



\### 5. Run the Application



```bash

streamlit run app.py

```



Open the application:



http://localhost:8501



\## 🤖 Supported AI Providers



\### Google Gemini

Uses the Google Gemini API to generate intelligent answers based on retrieved PDF content.



\### Ollama

Supports locally running language models through Ollama.



Example:



```bash

ollama pull qwen2.5:3b

```



Start Ollama and select it in the application.



\*Note: Ollama requires a locally running Ollama service. It is not directly available from a cloud-hosted Streamlit application unless separately configured.\*



\## 🌐 Deployment



The application can be deployed using Streamlit Community Cloud.



1\. Push the project to GitHub.

2\. Visit https://share.streamlit.io/

3\. Connect your GitHub repository.

4\. Select `app.py` as the main application file.

5\. Add your Gemini API key and model name under Streamlit app Secrets.

6\. Deploy the application.



\## 🔮 Future Enhancements



\- Automatic PDF summarization.

\- Support for multiple PDF documents.

\- Chat history and conversation management.

\- Document comparison.

\- OCR support for scanned PDFs.

\- Multimodal document understanding.

\- Improved retrieval and reranking.

\- Persistent vector database storage.



\## 👨‍💻 Author



\*\*Mahadev Srinath Goud\*\*



Full Stack Developer | AI \& Generative AI Enthusiast



\- GitHub: https://github.com/mahadevsrinathgoud



\---



⭐ If you find this project useful, consider giving it a star!

