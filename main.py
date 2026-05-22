import pdfplumber
import re

# Skills database
SKILLS = {

    # Programming
    "python",
    "java",
    "c++",
    "sql",
    "javascript",

    # Data Science
    "machine learning",
    "ml",
    "deep learning",
    "nlp","natural language processing"
    "pandas",
    "numpy",
    "tensorflow",
    "pytorch",

    # Cloud & Tools
    "aws",
    "docker",
    "git",
    "github",

    # Analytics
    "power bi",
    "tableau",
    "excel",
    "data analysis",

    # UI/UX Design
    "figma",
    "adobe xd",
    "wireframing",
    "prototyping",
    "user flows",
    "information architecture",
    "usability testing",
    "interaction design",

    # UX Research
    "user research",
    "interviews",
    "persona creation",
    "journey mapping",
    "survey design",
    "competitive analysis",

    # Product Design
    "design thinking",
    "product design",
    "design systems",
    "accessibility",
    "visual design",

    # Graphic Design
    "photoshop",
    "illustrator",
    "canva",

    # Soft Skills
    "communication",
    "leadership",
    "teamwork",
    "problem solving",
    "project management"
}

# Extract text from PDF
def extract_pdf_text(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + " "

    return text.lower()


# Clean text
def preprocess(text):

    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    
    return text


# Extract skills from text
def extract_skills(text):
    
    text = preprocess(text)
    found_skills = set()

    for skill in SKILLS:

        if skill in text:
            found_skills.add(skill)
            
    return found_skills


# Main analysis function
def analyze_resume(pdf_path, job_description):

    resume_text = extract_pdf_text(pdf_path)
    
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)
    
    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    score = round(len(matched) / len(jd_skills) * 100,2) if jd_skills else 0

    return score, matched, missing


#stream lit UI 

import streamlit as st
import tempfile

st.title("CareerFit Analyzer")
st.write("Upload a resume PDF and paste a job description.")

# Upload PDF
uploaded_file = st.file_uploader("Upload Resume",type=["pdf"])

# Job description input
job_description = st.text_area("Paste Job Description",height=250)

# Analyze button
if st.button("Analyze"):

    # Check inputs
    if uploaded_file is None:
        st.error("Please upload a resume PDF.")
    
    elif job_description.strip() == "":
        st.error("Please paste a job description.")

    else:
        # Save uploaded PDF temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp:

            tmp.write(uploaded_file.read())
            pdf_path = tmp.name

        # Run NLP analysis
        score, matched, missing = analyze_resume(
            pdf_path,
            job_description
        )

        st.subheader("Match Score")
        st.metric("Compatibility", f"{score}%")

        # Matched skills
        st.subheader("Matched Skills")

        if matched:
            for skill in sorted(matched):
                st.success(skill)
        else:
            st.warning("No matching skills found.")

        # Missing skills
        st.subheader("Missing Skills")

        if missing:
            for skill in sorted(missing):
                st.error(skill)
        else:
            st.success("No missing skills detected.")