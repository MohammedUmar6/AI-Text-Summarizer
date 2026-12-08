
import os
import shutil
import streamlit as st

# Load Groq API key from Streamlit Cloud Secrets
try:
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass

from summarizer import summarize_text
from pypdf import PdfReader

import pytesseract
import pymupdf
import io

from PIL import Image

# Tesseract configuration for local Windows and cloud Linux
if os.name == "nt":
    pytesseract.pytesseract.tesseract_cmd = (
        r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    )
else:
    pytesseract.pytesseract.tesseract_cmd = (
        shutil.which("tesseract") or "tesseract"
    )


# Page configuration
st.set_page_config(page_title="AI Text Summarizer", page_icon="📝", layout="centered")


# Custom CSS
st.markdown(
    """
    <style>

        .main {
            background-color: #101114;
        }

        h1 {
            text-align: center;
            color: #4DA8FF !important;
            font-weight: 700;
        }

        .stTextArea textarea {
            border-radius: 12px;
            border: 1px solid #4DA8FF;
        }

        .stButton button {
            background-color: #1677D2;
            color: white;
            border-radius: 8px;
            border: none;
            padding: 10px 20px;
            font-weight: 600;
        }

        .stButton button:hover {
            background-color: #0D5EAC;
            color: white;
        }
        /* Make summary text wrap while preserving copy button */
div[data-testid="stCode"] pre {
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
    word-break: break-word !important;
}

div[data-testid="stCode"] code {
    white-space: pre-wrap !important;
}
/* Professional font for generated summaries */
div[data-testid="stCode"] pre,
div[data-testid="stCode"] code {
    font-family: Arial, sans-serif !important;
    font-size: 15px !important;
    line-height: 1.7 !important;
    white-space: pre-wrap !important;
    overflow-wrap: anywhere !important;
}  
    </style>
    """,
    unsafe_allow_html=True,
)


# Session state
if "upload_version" not in st.session_state:
    st.session_state.upload_version = 0


# Clear function
def clear_inputs():
    st.session_state.user_text = ""
    st.session_state.upload_version += 1


# Application title
st.title("AI Text Summarizer")

st.write(
    "Enter your text below and generate a summary " "using Artificial Intelligence."
)


# Text input
user_text = st.text_area(
    "Enter your text here:",
    height=250,
    placeholder="Paste your text here...",
    key="user_text",
)


# Document upload
st.subheader("Or Upload a Document")

uploaded_file = st.file_uploader(
    "Upload your PDF or TXT file",
    type=["pdf", "txt"],
    key=f"uploaded_file_{st.session_state.upload_version}",
)


# Text extraction

# Separate document text
document_text = ""

if uploaded_file is not None:

    try:

        # PDF extraction
        if uploaded_file.type == "application/pdf":

            pdf_reader = PdfReader(uploaded_file)

            extracted_text = ""

            for page in pdf_reader.pages:
                extracted_text += page.extract_text() or ""

            # Use OCR for scanned PDFs
            if not extracted_text.strip():

                st.info("Using OCR to read scanned PDF...")

                pdf_document = pymupdf.open(
                    stream=uploaded_file.getvalue(), filetype="pdf"
                )

                extracted_text = ""

                for page in pdf_document:

                    pix = page.get_pixmap(dpi=200)

                    image = Image.open(io.BytesIO(pix.tobytes("png")))

                    extracted_text += pytesseract.image_to_string(image, lang="eng")

                pdf_document.close()

        # TXT extraction
        else:

            extracted_text = uploaded_file.getvalue().decode("utf-8")

        if extracted_text.strip():

            document_text = extracted_text

            st.success("Document text extracted successfully!")

        else:

            st.warning("No readable text found in the document.")

    except Exception as e:

        st.error(f"Error reading document: {e}")


# Separate word counts
st.write(f"Manual Text Word Count: {len(user_text.split())}")

st.write(f"Document Word Count: {len(document_text.split())}")


# Summary length selection
length = st.selectbox("Choose Summary Length:", ["Short", "Medium", "Long"])


# Summary format selection
style = st.selectbox("Choose Summary Format:", ["Paragraph", "Bullet points"])


# Clear / Reset button
st.button("Clear / Reset", on_click=clear_inputs)


# Generate separate summaries
if st.button("Generate Summary"):

    if not user_text.strip() and not document_text.strip():

        st.warning("Please enter text or upload a document.")

    else:

        # Create two horizontal columns
        col1, col2 = st.columns(2)

        # LEFT COLUMN - Manual Text Summary
        with col1:

            if user_text.strip():

                st.markdown("## Manual Text Summary")

                with st.spinner("Summarizing manual text..."):

                    try:

                        manual_result = summarize_text(user_text, length, style)

                        with st.container(border=True):

                            st.code(manual_result, language=None)

                            st.caption(f"Words: {len(manual_result.split())}")

                        st.download_button(
                            label="Download Manual Summary",
                            data=manual_result,
                            file_name="Manual_Text_Summary.txt",
                            mime="text/plain",
                        )

                    except Exception as e:

                        st.error(f"Manual summary failed: {e}")

        # RIGHT COLUMN - Document Summary
        with col2:

            if document_text.strip():

                st.markdown("## Document Summary")

                with st.spinner("Summarizing document..."):

                    try:

                        document_result = summarize_text(document_text, length, style)

                        with st.container(border=True):

                            st.code(document_result, language=None)

                            st.caption(f"Words: {len(document_result.split())}")

                        st.download_button(
                            label="Download Document Summary",
                            data=document_result,
                            file_name="Document_Summary.txt",
                            mime="text/plain",
                        )

                    except Exception as e:

                        st.error(f"Document summary failed: {e}")
