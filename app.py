
import os
import streamlit as st

from dotenv import load_dotenv
from rag import process_pdf, answer_question


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


def get_config(key, default=""):
    """Read configuration from Streamlit Secrets or local .env."""

    try:
        value = st.secrets.get(key, default)

        if value:
            return value

    except Exception:
        pass

    return os.getenv(key, default)


# ==========================================
# 2. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide"
)


# ==========================================
# 3. APPLICATION TITLE
# ==========================================

st.title("🤖 AI Document Knowledge Assistant")

st.write(
    "Upload a PDF document and ask questions. "
    "Get intelligent answers using Generative AI and RAG."
)

st.divider()


# ==========================================
# 4. INITIALIZE SESSION STATE
# ==========================================

if "index" not in st.session_state:
    st.session_state.index = None

if "chunks" not in st.session_state:
    st.session_state.chunks = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_file" not in st.session_state:
    st.session_state.processed_file = None


# ==========================================
# 5. SIDEBAR SETTINGS
# ==========================================

st.sidebar.header("⚙️ Settings")

provider = st.sidebar.selectbox(
    "Select AI Model",
    ["Gemini", "Ollama"]
)


# Gemini API key
api_key = ""

if provider == "Gemini":

    api_key = get_config("GEMINI_API_KEY")

    st.sidebar.success("Gemini selected")

    if not api_key:

        api_key = st.sidebar.text_input(
            "Gemini API Key",
            type="password",
            help="Enter your Google Gemini API key."
        )

    st.sidebar.caption(
        "Using Google Gemini for AI responses."
    )


# Ollama model
ollama_model = get_config(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)

if provider == "Ollama":

    ollama_model = st.sidebar.text_input(
        "Ollama Model",
        value=ollama_model
    )

    st.sidebar.caption(
        "Ollama requires a locally running Ollama service."
    )


# ==========================================
# 6. PDF UPLOAD SECTION
# ==========================================

st.subheader("📄 1. Upload Your PDF")

uploaded_file = st.file_uploader(
    "Choose a PDF document",
    type=["pdf"]
)


if uploaded_file:

    st.success(
        f"Selected document: {uploaded_file.name}"
    )

    if st.button(
        "Process Document",
        type="primary"
    ):

        with st.spinner(
            "Extracting text and creating embeddings..."
        ):

            try:

                index, chunks = process_pdf(
                    uploaded_file.getvalue()
                )

                st.session_state.index = index

                st.session_state.chunks = chunks

                st.session_state.messages = []

                st.session_state.processed_file = (
                    uploaded_file.name
                )

                st.success(
                    f"Document processed successfully! "
                    f"{len(chunks)} chunks created."
                )

            except Exception as e:

                st.error(
                    f"Document processing error: {e}"
                )


# ==========================================
# 7. CHAT SECTION
# ==========================================

st.divider()

st.subheader("💬 2. Ask Questions About Your Document")


if st.session_state.index is None:

    st.info(
        "Please upload and process a PDF document first."
    )

else:

    st.caption(
        f"Currently loaded: {st.session_state.processed_file}"
    )

    # Display previous chat messages
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                if message.get("sources"):

                    with st.expander(
                        "📚 View Source Documents"
                    ):

                        for source in message["sources"]:

                            st.write(
                                f"**Page {source['page']}**"
                            )

                            st.write(
                                source["text"]
                            )

                            st.divider()


    # User question input
    question = st.chat_input(
        "Ask something about your document..."
    )


    if question:

        # Display user message
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)


        # Generate AI response
        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:

                    answer, sources = answer_question(
                        question=question,
                        index=st.session_state.index,
                        chunks=st.session_state.chunks,
                        provider=provider,
                        api_key=api_key,
                        ollama_model=ollama_model
                    )

                    st.markdown(answer)

                    # Display source documents
                    with st.expander(
                        "📚 View Source Documents"
                    ):

                        for source in sources:

                            st.write(
                                f"**Page {source['page']}**"
                            )

                            st.write(
                                source["text"]
                            )

                            st.divider()


                    # Save assistant response
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })


                except Exception as e:

                    st.error(
                        f"Error generating answer: {e}"
                    )


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Document Knowledge Assistant | "
    "Powered by Generative AI, RAG, FAISS and Streamlit"
)
