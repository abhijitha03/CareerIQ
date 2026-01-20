# 🧠 CareerIQ  
### Career Intelligence & ATS Optimization Platform

CareerIQ is an AI-driven career intelligence platform that analyzes resumes to evaluate ATS compatibility, role readiness, and skill gaps using NLP-based techniques and weighted scoring models. It provides explainable insights and personalized learning roadmaps to improve employability.

---

## 🚀 Features

- **NLP-based Skill Extraction**
  - Uses TF-IDF vectorization for context-aware skill detection
  - Avoids basic keyword-only matching

- **Role Compatibility Matrix**
  - Evaluates resume compatibility across multiple job roles
  - Uses weighted skill graphs inspired by ATS systems

- **ATS Keyword Gap Detection**
  - Identifies missing high-impact keywords used by Applicant Tracking Systems
  - Helps improve resume visibility during automated screening

- **Career Readiness Index (CRI)**
  - Composite score based on:
    - Role skill match
    - ATS keyword coverage
    - Project presence
    - GitHub visibility

- **Explainable AI Insights**
  - Provides clear reasons behind low or high scores
  - Highlights missing skills, experience gaps, and ATS weaknesses

- **Personalized Learning Roadmap**
  - Generates a structured, month-wise learning plan
  - Recommends relevant courses for missing skills

---

## 🧩 System Architecture

Resume Upload
↓
PDF Text Extraction
↓
NLP Skill Extraction (TF-IDF)
↓
ATS Keyword Gap Analysis
↓
Weighted Role Compatibility Scoring
↓
Career Readiness Index (CRI)
↓
Learning Roadmap Generator
↓
Streamlit User Interface

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit  
- **NLP & ML:** Scikit-learn (TF-IDF, Cosine Similarity)  
- **PDF Processing:** PyPDF2  
- **Programming Language:** Python  

---

## 📂 Project Structure

career_intelligence/
│
├── app.py
├── requirements.txt
└── README.md

---

## ▶️ How to Run the Project

1. Clone the repository:
```bash
git clone https://github.com/your-username/careeriq.git
cd careeriq
pip install -r requirements.txt
streamlit run app.py

📊 Output Metrics

Role Compatibility Score (%)

Career Readiness Index (0–100)

Missing ATS Keywords

Skill Gap Analysis

Personalized Learning Roadmap

🎯 Use Cases

Resume optimization for ATS screening

Career readiness evaluation for students and freshers

Skill-gap identification for targeted upskilling

Career path exploration across multiple roles

🔮 Future Enhancements

Integration with real job descriptions

Knowledge graph–based skill relationships

ML-based ranking model for resume scoring

Downloadable PDF career analysis report

LLM-based feedback generation

📄 License

This project is for educational and research purposes.


---

