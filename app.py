
import streamlit as st
import fitz
import google.generativeai as genai
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
import os
from dotenv import load_dotenv

load_dotenv()
# ---------------------------------------
# Page Configuration
# ---------------------------------------
st.set_page_config(
    page_title="AI Research Paper Summarizer",
    page_icon="🤖",
    layout="wide"
)

# ---------------------------------------
# Header
# ---------------------------------------
st.title("🤖 AI Research Paper Summarizer")
st.markdown("---")

st.header("📄 Upload Research Paper")

st.markdown(
    """
Upload a research paper in **PDF format**.

This application will automatically:

- 📄 Extract the title
- 👨‍🔬 Extract the authors
- 📝 Extract the abstract
- 🔑 Extract the keywords
- 🤖 Generate an AI summary using Gemini
- 📥 Download the summary
"""
)

st.markdown("---")


# ---------------------------------------
# Upload PDF
# ---------------------------------------
uploaded_file = st.file_uploader(
    "📂 Upload an MDPI Research Paper (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()

    pdf = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    page_count = len(pdf)

    st.success("✅ PDF uploaded successfully!")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📄 File Name", uploaded_file.name)

    with col2:
        st.metric("📏 Size (KB)", round(uploaded_file.size / 1024, 2))

    with col3:
        st.metric("📚 Pages", page_count)

st.markdown("---")

st.divider()
# ------------------------------------
# Read PDF
# ------------------------------------

if uploaded_file is not None:

    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    full_text = ""

    for page in pdf:
        full_text += page.get_text()

    st.success("📄 PDF text extracted successfully!")

with st.expander("📖 PDF Preview", expanded=False):

    st.text_area(
        "Extracted Text",
        full_text[:3000],
        height=300,
        key="preview_text"
    )

pdf_bytes = uploaded_file.getvalue()

pdf = fitz.open(
    stream=pdf_bytes,
    filetype="pdf"
)
page_count = len(pdf)

full_text = ""

for page in pdf:
    full_text += page.get_text()

# Convert PDF text into lines
lines = full_text.split("\n")

# ----------------------------------------
# Extract Title
# ----------------------------------------

title = "Not Found"

lines = full_text.split("\n")

for i, line in enumerate(lines):

    line = line.strip()

    if len(line) > 20:

        title = line

        # If next line continues the title
        if i + 1 < len(lines):

            next_line = lines[i + 1].strip()

            if (
                len(next_line) < 60
                and "," not in next_line
                and "abstract" not in next_line.lower()
            ):
                title += " " + next_line

        break

st.divider()

with st.expander("📄 Extracted Title", expanded=True):

    st.text_area(
        "Title",
        title,
        height=70,
        key="title_box"
    )

# ============================
# Extract Authors
# ============================

authors = "Not Found"

for i, line in enumerate(lines):

    if "Human Paraoxonase-2" in line:

        author_lines = []

        # Skip the title continuation ("and Modulation")
        for j in range(i + 2, min(i + 6, len(lines))):

            text = lines[j].strip()

            if text == "":
                break

            author_lines.append(text)

        authors = " ".join(author_lines)

        # Remove symbols
        authors = authors.replace("*", "")
        authors = authors.replace("†", "")
        authors = authors.replace("‡", "")
        authors = authors.replace("§", "")
        authors = authors.replace("¶", "")

        # Remove extra spaces
        authors = " ".join(authors.split())

        break

with st.expander("👨‍🔬 Extracted Authors", expanded=False):

    st.text_area(
        "Authors",
        authors,
        height=100,
        key="authors_box"
    )
# ============================
# Extract Keywords
# ============================

keywords = "Not Found"

for i, line in enumerate(lines):

    if "Keywords" in line:

        keyword_text = line.replace("Keywords:", "").replace("Keywords", "").strip()

        j = i + 1

        while j < len(lines):

            current = lines[j].strip()

            # Stop when Introduction starts
            if current.startswith("1.") or "Introduction" in current:
                break

            if current != "":
                keyword_text += " " + current

            j += 1

        keywords = keyword_text.strip()
        break

with st.expander("🔑 Extracted Keywords", expanded=False):

    st.text_area(
        "Keywords",
        keywords,
        height=120,
        key="keywords_box"
    )

# ============================
# Extract Abstract
# ============================

abstract = "Not Found"

for i, line in enumerate(lines):

    # Find the line containing "Abstract"
    if "Abstract" in line:

        # If Abstract text starts on the same line
        abstract = line.replace("Abstract:", "").replace("Abstract", "").strip()

        j = i + 1

        while j < len(lines):

            current = lines[j].strip()

            # Stop when Keywords appear
            if "Keywords" in current:
                break

            if current != "":
                abstract += " " + current

            j += 1

        break

with st.expander("📝 Extracted Abstract", expanded=False):

    st.text_area(
        "Abstract",
        abstract,
        height=250,
        key="abstract_box"
    )
# ============================
# Gemini API
# ============================

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

prompt = f"""
You are an expert scientific researcher.

Read the following research paper carefully and generate a professional summary.

Return the output in this exact format:

# Paper Summary

## 1. Research Objective
Explain the main aim of the paper in 2–3 sentences.

## 2. Background
Briefly explain why this research is important.

## 3. Methodology
Describe how the study was carried out.

## 4. Key Findings
List the most important findings using bullet points.

## 5. Conclusion
Summarize the conclusion.

## 6. Future Scope
Suggest possible future research.

Paper:

{full_text}
"""
if st.button("🤖 Generate AI Summary"):

    with st.spinner("🤖 Gemini is reading your paper..."):

        response = model.generate_content(prompt)
        ai_summary = response.text

    st.success("✅ Summary Generated!")

    with st.expander("🤖 AI Summary", expanded=True):

        st.text_area(
            "AI Summary",
            ai_summary,
            height=300,
            key="summary_box"
        )

        st.download_button(
            label="📥 Download AI Summary",
            data=ai_summary,
            file_name="AI_Summary.txt",
            mime="text/plain"
        )