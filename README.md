# 📄 AI-Powered Resume Screening & Ranking System

An intelligent automated recruitment and candidate shortlisting web application built using **Python**, **Natural Language Processing (NLP)**, **TF-IDF Vectorization**, and **Cosine Similarity**. This system evaluates multiple candidate resumes against a given job description and ranks them objectively based on skill and keyword relevance.

---

## 📌 Project Overview
Manual resume screening is time-consuming, repetitive, and prone to human bias—especially when recruiters receive dozens or hundreds of applications for a single role. This project solves that bottleneck by automating PDF text extraction, natural language preprocessing, vectorization, and similarity scoring in real time through an interactive **Streamlit** dashboard.

---

## ✨ Key Features
- **Multi-Resume Batch Upload:** Upload single or multiple candidate resumes simultaneously in `.pdf` format.
- **Automated PDF Text Extraction:** Extracts raw textual content across multi-page resumes using `PyPDF2`.
- **NLP Text Preprocessing:** Cleans special characters, normalizes casing, and removes common English stop-words.
- **TF-IDF + Cosine Similarity Scoring:** Converts unstructured text into weighted numerical vectors and calculates an accurate **Match Score (%)** for every candidate.
- **Skill Gap & Keyword Analysis:** Automatically highlights **Matched Skills/Keywords** and **Missing Keywords** for transparent evaluation.
- **Interactive Ranking & Visualization:** Displays a sorted leaderboard table alongside a visual **Match Score Comparison Bar Chart**.

---

## 🛠️ Tech Stack & Libraries

| Component | Technology Used |
| :--- | :--- |
| **Programming Language** | Python 3.x |
| **Web Frontend & Visualization** | Streamlit |
| **PDF Parsing** | PyPDF2 |
| **Machine Learning / NLP** | Scikit-Learn (`TfidfVectorizer`, `cosine_similarity`) |
| **Data Manipulation** | Pandas |

---

## ⚙️ How It Works (System Architecture)
1. **Input Acquisition:** The user enters the target Job Description and uploads candidate `.pdf` resumes.
2. **Text Cleaning:** Regular expressions (`re`) strip punctuation/numbers and convert text to lowercase.
3. **Feature Extraction (TF-IDF):** `TfidfVectorizer(stop_words='english')` weighs important domain keywords higher than common words.
4. **Similarity Computation:** `cosine_similarity` computes the cosine angle between the Job Description vector and each Resume vector (`0%` to `100%`).
5. **Candidate Ranking:** Resumes are sorted in descending order of match percentage and presented with keyword insights.

---

## 📂 Project Structure
```text
resume-screening-system/
├── app.py               # Main Streamlit web application & NLP ranking engine
├── requirements.txt     # Required Python dependencies
└── README.md            # Project documentation & setup guide
```

---

## 💻 Windows Installation & Setup Guide

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd resume-screening-system
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

4. **Open in Browser:**
   Navigate to `http://localhost:8501` if it does not open automatically.

---

## 🚀 Future Enhancements
- Semantic contextual matching using Transformer embeddings (BERT / Sentence-Transformers).
- Optical Character Recognition (OCR) support for scanned image-based PDF resumes.
- Exportable CSV/Excel shortlisting reports for HR workflows.

---

## 📜 License
Developed for academic and educational purposes (**BCA Final Year Project

---
## Team Members
* **Pooja Shukla**
* **Sonak Tanjorkar** (`24S01BCA0069`)
* **Sakshi Panchal** (`24S01BCA0052`)
