import streamlit as st
import PyPDF2
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------ Page Config ------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get instant AI-based analysis")

# ------------------ Functions ------------------

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

def extract_skills(text):
    skills_list = [
        "python","java","c","c++","machine learning","deep learning",
        "data science","sql","html","css","javascript","react",
        "streamlit","flask","django","nlp","opencv","tensorflow","pytorch"
    ]
    found_skills = []
    text = text.lower()
    for skill in skills_list:
        if re.search(r"\b" + skill + r"\b", text):
            found_skills.append(skill)
    return found_skills

def calculate_similarity(resume_text, job_desc):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_desc])
    similarity = cosine_similarity(vectors)[0][1]
    return round(similarity * 100, 2)

# ------------------ UI ------------------

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_description = st.text_area(
    "Paste Job Description (Optional)",
    placeholder="Paste the job description here..."
)

if uploaded_file is not None:
    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("📌 Extracted Resume Text")
    st.text_area("", resume_text, height=200)

    # Skills
    skills = extract_skills(resume_text)
    st.subheader("🛠 Detected Skills")

    if skills:
        st.success(", ".join(skills))
    else:
        st.warning("No relevant skills detected")

    # Similarity
    if job_description.strip() != "":
        score = calculate_similarity(resume_text, job_description)
        st.subheader("📊 Resume Match Score")
        st.progress(score / 100)
        st.write(f"**Match Percentage:** {score}%")

    # Suggestions
    st.subheader("✅ Improvement Suggestions")
    suggestions = []

    if "project" not in resume_text.lower():
        suggestions.append("Add more project details with technologies used.")
    if "intern" not in resume_text.lower():
        suggestions.append("Include internships or practical experience.")
    if len(skills) < 5:
        suggestions.append("Mention more technical skills relevant to the job.")
    if "certification" not in resume_text.lower():
        suggestions.append("Add relevant certifications.")

    if suggestions:
        for s in suggestions:
            st.write("•", s)
    else:
        st.success("Your resume looks strong!")

st.markdown("---")
