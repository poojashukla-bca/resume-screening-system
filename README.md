# AI-Powered Resume Screening & Ranking System

An intelligent web application that automates candidate resume screening and ranking against a job description using **Natural Language Processing (NLP)**, **TF-IDF Vectorization**, and **Cosine Similarity**.

## Tech Stack
- **Python 3**
- **Streamlit** (Web Interface & Bar Chart Visualization)
- **PyPDF2** (PDF Text Extraction)
- **Scikit-Learn** (`TfidfVectorizer` & `cosine_similarity`)
- **Pandas** (Data Processing & Ranking Table)

## Windows Setup & Run Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   streamlit run app.py
   ```
3. Open `http://localhost:8501` in your browser.