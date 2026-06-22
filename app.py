import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

# Page Setup
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Assistant")

st.write("Upload your PDF notes and let AI help you study.")

# Upload PDF
uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file:

    st.success("PDF uploaded successfully!")

    st.write("File Name:", uploaded_file.name)

    # Read PDF
    pdf_reader = PdfReader(uploaded_file)

    pdf_text = ""

    for page in pdf_reader.pages:
        text = page.extract_text()

        if text:
            pdf_text += text

    # Show PDF Content
    st.subheader("PDF Content")

    st.text_area(
        "Extracted Text",
        pdf_text[:3000],
        height=250
    )

    col1, col2 = st.columns(2)

    # SUMMARY BUTTON
    with col1:

        if st.button("📝 Generate Summary"):

            try:

                with st.spinner("Generating summary..."):

                    prompt = f"""
                    Create an exam-oriented summary of the following study material.

                    Requirements:
                    - Use simple language
                    - Use bullet points
                    - Highlight important concepts
                    - Make it suitable for revision

                    Content:

                    {pdf_text[:12000]}
                    """

                    response = model.generate_content(prompt)

                    st.subheader("📖 AI Summary")

                    st.write(response.text)

            except Exception as e:

                st.error(f"Error: {e}")

    # MCQ BUTTON
    with col2:

        if st.button("🎯 Generate MCQs"):

            try:

                with st.spinner("Generating MCQs..."):

                    prompt = f"""
                    Create 15 multiple-choice questions from the following study material.

                    Format:

                    Q1.
                    A)
                    B)
                    C)
                    D)

                    Answer:

                    Study Material:

                    {pdf_text[:12000]}
                    """

                    response = model.generate_content(prompt)

                    st.subheader("🎯 AI Generated MCQs")

                    st.write(response.text)

            except Exception as e:

                st.error(f"Error: {e}")