import streamlit as st
import PyPDF2
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ------------------ CONFIG ------------------
st.set_page_config(page_title="Career Intelligence Platform", page_icon="🧠", layout="wide")
st.title("CareerIQ")

# ------------------ DATA ------------------

ROLE_SKILL_GRAPH = {
    "AI Engineer": {
        "skills": {
            "python": 0.9, "deep learning": 0.9, "nlp": 0.7,
            "opencv": 0.6, "tensorflow": 0.8, "deployment": 0.6
        }
    },
    "Data Scientist": {
        "skills": {
            "python": 0.9, "machine learning": 0.9, "sql": 0.7,
            "statistics": 0.8, "data analysis": 0.6
        }
    },
    "ML Engineer": {
        "skills": {
            "python": 0.9, "machine learning": 0.9,
            "pytorch": 0.8, "deployment": 0.8, "docker": 0.6
        }
    }
}

COURSE_LINKS = {
    "deployment": "https://www.coursera.org/learn/mlops-machine-learning-duke",
    "nlp": "https://www.coursera.org/learn/language-processing",
    "deep learning": "https://www.coursera.org/specializations/deep-learning",
    "docker": "https://www.udemy.com/course/docker-and-kubernetes-the-complete-guide",
    "statistics": "https://www.coursera.org/learn/statistics-with-python"
}

ATS_KEYWORDS = [
    "model deployment", "feature engineering", "rest api",
    "scalable systems", "cloud", "mlops", "data pipeline"
]

# ------------------ FUNCTIONS ------------------

def extract_text(pdf):
    reader = PyPDF2.PdfReader(pdf)
    return " ".join(page.extract_text() for page in reader.pages).lower()

def extract_candidate_skills(text):
    vocab = list({k for role in ROLE_SKILL_GRAPH.values() for k in role["skills"]})
    tfidf = TfidfVectorizer(vocabulary=vocab)
    vec = tfidf.fit_transform([text]).toarray()[0]
    skills = {vocab[i]: vec[i] for i in range(len(vocab)) if vec[i] > 0}
    return skills

def ats_keyword_gap(text):
    missing = [k for k in ATS_KEYWORDS if k not in text]
    return missing

def compute_role_score(candidate_skills, role_skills):
    score = 0
    max_score = sum(role_skills.values())
    for skill, weight in role_skills.items():
        if skill in candidate_skills:
            score += weight * min(candidate_skills[skill], 1)
    return round((score / max_score) * 100, 2)

def career_readiness_index(role_score, ats_gap, resume_text):
    cri = 0
    cri += role_score * 0.5
    cri += (1 - len(ats_gap)/len(ATS_KEYWORDS)) * 30
    cri += 10 if "github" in resume_text else 0
    cri += 10 if "project" in resume_text else 0
    return round(cri, 2)

def generate_learning_path(missing_skills):
    roadmap = {}
    month = 1
    for skill in missing_skills:
        roadmap.setdefault(f"Month {month}", []).append(skill)
        if len(roadmap[f"Month {month}"]) == 2:
            month += 1
    return roadmap

# ------------------ UI ------------------

uploaded_file = st.file_uploader("📤 Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    resume_text = extract_text(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("🛠 Extracted Skills (TF-IDF)")
        candidate_skills = extract_candidate_skills(resume_text)
        st.write(candidate_skills)

        st.subheader("📌 ATS Keyword Gaps")
        missing_ats = ats_keyword_gap(resume_text)
        st.error(", ".join(missing_ats) if missing_ats else "No major ATS gaps")

    with col2:
        st.subheader("📊 Role Compatibility Matrix")
        role_scores = {}
        for role, data in ROLE_SKILL_GRAPH.items():
            role_scores[role] = compute_role_score(candidate_skills, data["skills"])
            st.metric(role, f"{role_scores[role]} %")

    st.markdown("---")

    st.subheader("🏆 Career Readiness Index (CRI)")
    best_role = max(role_scores, key=role_scores.get)
    cri_score = career_readiness_index(role_scores[best_role], missing_ats, resume_text)

    st.progress(cri_score / 100)
    st.success(f"Best Fit Role: **{best_role}**")
    st.write(f"CRI Score: **{cri_score} / 100**")

    # Explainability
    st.subheader("🧠 Why this score?")
    if missing_ats:
        st.write("• Missing high-impact ATS keywords")
    if "deployment" not in candidate_skills:
        st.write("• Lack of model deployment experience")
    if "github" not in resume_text:
        st.write("• GitHub profile not detected")

    # Learning Path
    st.subheader("📚 Personalized Learning Roadmap")
    role_required = ROLE_SKILL_GRAPH[best_role]["skills"]
    missing_skills = list(set(role_required) - set(candidate_skills))

    roadmap = generate_learning_path(missing_skills)
    for month, skills in roadmap.items():
        st.write(f"**{month}:**")
        for skill in skills:
            link = COURSE_LINKS.get(skill, "#")
            st.markdown(f"- {skill} → [Course Link]({link})")


