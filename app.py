
import streamlit as st
import os

from dotenv import load_dotenv
from rag import process_pdf, answer_question

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide"
)

# Application title
st.title("🤖 AI Document Knowledge Assistant")

st.write(
    "Upload a PDF and ask questions. "
    "Get intelligent answers using Generative AI and RAG."
)

# Initialize session state
if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.header("Settings")

provider = st.sidebar.selectbox(
    "Select LLM Provider",
    ["Ollama", "Gemini"]
)

api_key = ""

if provider == "Gemini":
    api_key = st.sidebar.text_input(
        "Gemini API Key",
        value=os.getenv("GEMINI_API_KEY", ""),
        type="password"
    )

ollama_model = st.sidebar.text_input(
    "Ollama Model",
    value=os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
)

# PDF upload
st.subheader("1. Upload your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)

if uploaded_file:

    st.success(f"Selected: {uploaded_file.name}")

    if st.button("Process Document", type="primary"):

        with st.spinner("Extracting text and creating embeddings..."):

            try:
                index, chunks = process_pdf(
                    uploaded_file.getvalue()
                )

                st.session_state.index = index
                st.session_state.chunks = chunks
                st.session_state.messages = []

                st.success(
                    f"Document processed successfully! "
                    f"{len(chunks)} chunks created."
                )

            except Exception as e:
                st.error(f"Processing error: {e}")

# Chat section
st.divider()

st.subheader("2. Ask Questions")

if st.session_state.index is None:

    st.info("Please upload and process a PDF first.")

else:

    # Display previous messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Question input
    question = st.chat_input(
        "Ask something about your document..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:
                    answer, sources = answer_question(
                        question,
                        st.session_state.index,
                        st.session_state.chunks,
                        provider,
                        api_key,
                        ollama_model
                    )

                    st.markdown(answer)

                    with st.expander("View source documents"):

                        for source in sources:
                            st.write(
                                f"Page {source['page']}"
                            )
                            st.write(source["text"])

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {e}")
