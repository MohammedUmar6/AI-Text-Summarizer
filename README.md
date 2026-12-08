# AI Text Summarizer

An AI-powered web application that transforms lengthy text and documents into clear, concise, and meaningful summaries using Large Language Models (LLMs).

🌐 **Live Application:** [Try AI Text Summarizer](https://ai-text-summarizer-ittfvekethnwlek7ar7tqx.streamlit.app/)

📂 **GitHub Repository:** [AI Text Summarizer](https://github.com/MohammedUmar6/AI-Text-Summarizer)

## Features

- **AI-Powered Summarization:** Generate meaningful summaries from lengthy text.
- **Document Upload:** Upload PDF and TXT files for summarization.
- **OCR Support:** Extract text from scanned PDF documents using Tesseract OCR.
- **Multiple Summary Lengths:** Choose the preferred summary length.
- **Multiple Formats:** Generate summaries in different formats.
- **Copy and Download:** Easily copy or download generated summaries.
- **User-Friendly Interface:** Simple and interactive Streamlit interface.
- **Cloud Deployment:** Access the application online from any device.

## Technology Stack

| Technology  | Purpose                   |
| ----------- | ------------------------- |
| Python      | Core programming language |
| Streamlit   | Web application interface |
| Groq API    | LLM inference             |
| GPT-OSS-20B | Language model            |
| PyMuPDF     | PDF processing            |
| Pypdf       | PDF text extraction       |
| Pytesseract | OCR processing            |
| Pillow      | Image processing          |

## Project Structure

```text
AI-Text-Summarizer/
│
├── app.py
├── summarizer.py
├── requirements.txt
├── packages.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/MohammedUmar6/AI-Text-Summarizer.git
```

### 2. Navigate to the project directory

```bash
cd AI-Text-Summarizer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Groq API key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Never upload your `.env` file or expose your API key publicly.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Deployment

The application is deployed using **Streamlit Community Cloud** and uses Groq API for cloud-based language model inference.

## Learning Outcomes

Through this project, I gained practical experience in
