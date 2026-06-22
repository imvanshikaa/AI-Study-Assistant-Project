import streamlit as st
import PyPDF2
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Page settings
st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)

# Sidebar
st.sidebar.title("📚 AI Study Assistant")
st.sidebar.write("Your personal exam preparation assistant.")

st.sidebar.markdown("---")

st.sidebar.info(
    """
    Features:
    - Upload PDF Notes
    - Extract Text
    - Generate AI Summary
    - Exam Preparation Support
    """
)

# Main Title
st.title("📚 AI Study Assistant")

st.markdown(
    """
    Upload your PDF notes and generate a concise AI-powered summary
    to help you prepare for exams faster.
    """
)

uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"]
)

if uploaded_file is not None:

    st.success("PDF uploaded successfully!")

    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    st.subheader("📄 File Details")
    st.write(f"**File Name:** {uploaded_file.name}")

    st.subheader("📖 Extracted Text Preview")

    st.text_area(
        "Preview",
        text[:2000],
        height=250
    )

    if st.button("🚀 Generate Exam Summary"):

        with st.spinner("Generating summary..."):

            try:

                model = genai.GenerativeModel("gemini-2.5-flash")

                prompt = f"""
                Create an exam-oriented summary from the following notes.

                Notes:
                {text[:10000]}

                Requirements:
                - Use headings
                - Use bullet points
                - Highlight important concepts
                - Make it easy for exam revision
                """

                response = model.generate_content(prompt)

                st.subheader("🧠 AI Generated Summary")

                st.markdown(response.text)

            except Exception as e:
                st.error(f"Error: {e}")

st.markdown("---")

st.caption(
    "Built using Python, Streamlit, PyPDF2 and Gemini AI"
)