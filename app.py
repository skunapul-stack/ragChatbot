import streamlit as st
from pdf_reader import read_pdf
from chatbot import (
    create_vectorstore,
    ask_pdf,
    ask_image,
    normal_chat
)

st.set_page_config(page_title="AI Assistant", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pdf_loaded" not in st.session_state:
    st.session_state.pdf_loaded = False


st.title("🤖 AI Assistant")

uploaded_pdf = st.sidebar.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

uploaded_image = st.sidebar.file_uploader(
    "Upload Image",
    type=["jpg", "jpeg", "png"]
)


# Process PDF once
if uploaded_pdf and not st.session_state.pdf_loaded:

    text = read_pdf(uploaded_pdf)

    create_vectorstore(text)

    st.session_state.pdf_loaded = True

    st.success("PDF ready for questions")


# Show previous chats
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# Chat input always visible
question = st.chat_input("Ask anything...")

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # PDF mode
    if uploaded_pdf:

        answer = ask_pdf(question)

    # Image mode
    elif uploaded_image:

        answer = ask_image(question, uploaded_image)

    # Normal chatbot
    else:

        answer = normal_chat(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)