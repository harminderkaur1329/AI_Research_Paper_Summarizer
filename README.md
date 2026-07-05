# 🤖 AI Research Paper Summarizer

An AI-powered web application that extracts important information from research papers and generates concise summaries using Google's Gemini AI.

Built with **Python**, **Streamlit**, **PyMuPDF**, and **Google Gemini API**.

---

## 📌 Features

- 📄 Upload research papers in PDF format
- 📖 Preview extracted PDF text
- 📝 Automatically extract:
  - Title
  - Authors
  - Keywords
  - Abstract
- 🤖 Generate an AI-powered summary using Gemini
- 📥 Download the generated summary
- 📊 Display PDF metadata:
  - File Name
  - File Size
  - Number of Pages
- 📂 Clean and user-friendly Streamlit interface

---

## 🛠 Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyMuPDF (fitz)
- ReportLab
- Regular Expressions (re)
- Git & GitHub

---

## 📸 Application Preview

> Screenshots will be added soon.

---

## 📁 Project Structure

```
AI-Research-Paper-Summarizer/
│
├── app.py
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── DejaVuSans.ttf
├── DejaVuSans-Bold.ttf           
├── .env.example      
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/harminderkaur1329/AI_Research_Paper_Summarizer.git
```

Move into the project folder:

```bash
cd AI-Research-Paper-Summarizer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
streamlit run app.py
```

---

## 📖 How to Use

1. Upload a research paper (PDF).
2. View the extracted information.
3. Generate an AI summary.
4. Download the summary.

---

## 🔮 Future Improvements

- Multiple PDF support
- DOI extraction
- Citation generation
- Reference extraction
- Research paper translation
- Chat with PDF (RAG)
- Export summary as PDF
- Paper comparison
- Keyword visualization
- AI-generated study notes

---

## 👩‍💻 Author

**Harminder Kaur**

B.Tech Biotechnology

Interested in:
- Artificial Intelligence
- Bioinformatics
- Biotechnology
- Data Analysis
- Medical Biotechnology



---

## 📄 License

This project is licensed under the MIT License.