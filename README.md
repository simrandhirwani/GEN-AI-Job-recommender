# Generative AI-Powered Job Recommender System

A Streamlit web application that **recommends jobs based on your resume** using **Google Gemini AI** and **Apify**.  
This app extracts your resume content, summarizes your skills, education, and experience, and fetches relevant jobs from **LinkedIn** and **Naukri** automatically.

---

## 🚀 Features

- **Resume Parsing:** Extracts text from PDF resumes using **PyMuPDF**.  
- **AI Summarization:** Summarizes skills, education, and experience using **Google Gemini API**.  
- **Job Recommendations:** Fetches jobs from **LinkedIn** and **Naukri** using **Apify API actors**.  
- **Interactive UI:** Built with **Streamlit** for an easy-to-use interface.  
- **Secure API Integration:** Gemini and Apify API keys stored safely via environment variables.

---


## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/simrandhirwani/GEN-AI-Job-recommender
cd Generative-AI-Powered-Job-Recommender-System
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Create a .env file with your API keys:

env
Copy code
GEMINI_API_KEY=your_gemini_api_key
APIFY_TOKEN=your_apify_token
⚡ Usage
Run the Streamlit app:

bash
Copy code
streamlit run app.py
Upload your resume (PDF)

Wait for AI summary of your skills and experience

View job recommendations from LinkedIn & Naukri

🛠️ Tech Stack
Python – Backend and AI integration

Streamlit – Web app frontend

Google Gemini API – AI summarization

Apify API – Job scraping automation

PyMuPDF – PDF text extraction
