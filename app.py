import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page Configuration
st.set_page_config(page_title="AI Resume Screening System", page_icon="📄", layout="wide")

# Function to extract text from PDF
def extract_text_from_pdf(file):
    pdf = PdfReader(file)
    text = ""
    for page in pdf.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + " "
    return text

# Function to clean text
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z0-9\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# Function to rank resumes using TF-IDF & Cosine Similarity
def rank_resumes(job_description, resumes_text):
    documents = [job_description] + resumes_text
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)
    
    # Compare job description (index 0) with all resumes (index 1 onwards)
    job_vector = tfidf_matrix[0:1]
    resume_vectors = tfidf_matrix[1:]
    scores = cosine_similarity(job_vector, resume_vectors).flatten()
    return scores

# Function to find matching & missing keywords
def analyze_keywords(job_desc, resume_text):
    vectorizer = TfidfVectorizer(stop_words='english')
    vectorizer.fit([job_desc])
    jd_keywords = set(vectorizer.get_feature_names_out())
    
    resume_words = set(resume_text.split())
    matched = sorted(list(jd_keywords.intersection(resume_words)))
    missing = sorted(list(jd_keywords - resume_words))
    return matched, missing

# --- UI Layout ---
st.title("📄 AI-Powered Resume Screening & Ranking System")
st.markdown("Upload candidate resumes (PDF) and paste a job description to rank candidates automatically using **NLP (TF-IDF & Cosine Similarity)**.")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Enter Job Description")
    job_description = st.text_area(
        "Paste the required role, skills, and qualifications here:",
        height=220,
        placeholder="Example: Looking for a Python Developer with experience in Machine Learning, SQL, Pandas, Scikit-Learn, REST APIs, and Git..."
    )

with col2:
    st.subheader("2. Upload Candidate Resumes")
    uploaded_files = st.file_uploader(
        "Upload one or more resumes in PDF format",
        type=["pdf"],
        accept_multiple_files=True
    )

if st.button("🔍 Screen & Rank Resumes", type="primary"):
    if not job_description.strip():
        st.warning("Please enter a Job Description first.")
    elif not uploaded_files:
        st.warning("Please upload at least one PDF resume.")
    else:
        with st.spinner("Analyzing resumes..."):
            cleaned_jd = clean_text(job_description)
            resumes_text = []
            file_names = []

            for file in uploaded_files:
                raw_text = extract_text_from_pdf(file)
                resumes_text.append(clean_text(raw_text))
                file_names.append(file.name)

            scores = rank_resumes(cleaned_jd, resumes_text)

            results = []
            for i, name in enumerate(file_names):
                match_percentage = round(scores[i] * 100, 2)
                matched_kw, missing_kw = analyze_keywords(cleaned_jd, resumes_text[i])
                results.append({
                    "Candidate Resume": name,
                    "Match Score (%)": match_percentage,
                    "Matched Skills/Keywords": ", ".join(matched_kw[:10]) if matched_kw else "None",
                    "Missing Keywords": ", ".join(missing_kw[:10]) if missing_kw else "None"
                })

            df = pd.DataFrame(results).sort_values(by="Match Score (%)", ascending=False).reset_index(drop=True)
            df.index += 1

            st.success("✅ Screening Complete! Here are the ranked candidates:")
            st.dataframe(df, use_container_width=True)

            st.subheader("📊 Match Score Comparison")
            st.bar_chart(df.set_index("Candidate Resume")["Match Score (%)"])