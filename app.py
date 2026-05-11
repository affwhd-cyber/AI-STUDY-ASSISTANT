
import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

from embedding import add_pdf_to_db
from rag_pipeline import ask_rag
from utils import save_uploaded_file

# =========================
# CONFIG
# =========================

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="centered"
)

# =========================
# LOAD ENV
# =========================

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY tidak ditemukan!")
    st.stop()

genai.configure(api_key=api_key)

# =========================
# MODEL
# =========================

model = genai.GenerativeModel("gemini-2.5-flash")

# =========================
# CREATE DATA FOLDER
# =========================

os.makedirs("data", exist_ok=True)

# =========================
# SESSION STATE
# =========================

if "messages" not in st.session_state:
    st.session_state.messages = []

# =========================
# HEADER
# =========================

st.title("📚 AI Study Assistant")
st.caption("RAG Chatbot menggunakan Gemini + PDF")

# =========================
# UPLOAD PDF
# =========================

st.subheader("📄 Upload Materi PDF")

uploaded_file = st.file_uploader(
    "Pilih PDF",
    type=["pdf"]
)

if uploaded_file:

    try:

        # simpan file
        file_path = save_uploaded_file(uploaded_file)

        # embedding
        with st.spinner("Memproses PDF..."):
            add_pdf_to_db(file_path)

        st.success("PDF berhasil diproses!")

    except Exception as e:
        st.error(f"Error: {e}")

# =========================
# CHAT
# =========================

st.subheader("💬 Chat AI")

# tampilkan chat lama
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# input user
user_input = st.chat_input(
    "Tanyakan sesuatu..."
)

if user_input:

    # tampilkan user
    with st.chat_message("user"):
        st.markdown(user_input)

    # simpan user
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # generate ai
    with st.chat_message("assistant"):

        with st.spinner("AI sedang berpikir..."):

            try:

                ai_response = ask_rag(
                    model=model,
                    user_input=user_input
                )

            except Exception as e:

                ai_response = f"Terjadi error: {e}"

            st.markdown(ai_response)

    # simpan ai
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response
    })
