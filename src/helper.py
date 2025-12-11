import fitz  # PyMuPDF
import google.generativeai as genai
from dotenv import load_dotenv
import os


load_dotenv()

# Configure Gemini API key
GEMINI_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_KEY)

# Load model once
model = genai.GenerativeModel("models/gemini-flash-lite-latest")


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def ask_openai(prompt, max_tokens=500):
    """
    Sends a prompt to Gemini API and returns the generated response.
    """
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.5,
            "max_output_tokens": max_tokens
        }
    )

    return response.text
