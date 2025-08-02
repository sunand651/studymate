import streamlit as st
from engine import QAEngine

st.set_page_config(page_title="PDF Q&A App", layout="centered")

st.title("📄 PDF Question Answering with Distilled SQuAD")

# PDF Upload
uploaded_file = st.file_uploader("Upload your PDF", type=["pdf"])
if uploaded_file:
    import PyPDF2
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""

    st.success("PDF uploaded and processed successfully!")

    engine = QAEngine(text)

    question = st.text_input("Ask a question from the document:")

    if question:
        with st.spinner("Finding the answer..."):
            answer = engine.answer_question(question)
            st.markdown(f"### 🔍 Answer:\n{answer}")
