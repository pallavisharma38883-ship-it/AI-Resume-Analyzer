import streamlit as st
import pdfplumber
import docx
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and get resume score, good points, missing skills, job roles, and suggestions.")

uploaded_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

if uploaded_file:

    if uploaded_file.type == "application/pdf":
        resume_text = extract_text_from_pdf(uploaded_file)
    else:
        resume_text = extract_text_from_docx(uploaded_file)

    resume_text_lower = resume_text.lower()

    st.subheader("📄 Resume Preview")
    st.write(resume_text[:1000])

    skills = [
        "python", "sql", "excel", "power bi", "tableau",
        "pandas", "numpy", "machine learning", "deep learning",
        "data analysis", "data visualization", "html", "css",
        "javascript", "react", "digital marketing", "seo"
    ]

    found_skills = [skill for skill in skills if skill in resume_text_lower]
    missing_skills = [skill for skill in skills if skill not in resume_text_lower]

    score = int((len(found_skills) / len(skills)) * 100)

    st.subheader("📊 Resume Score")
    st.progress(score)
    st.write(f"Resume Score: {score}/100")

    st.subheader("✅ Skills Found")
    if found_skills:
        for skill in found_skills:
            st.success(skill)
    else:
        st.warning("No major skills found.")

    st.subheader("❌ Missing Skills")
    for skill in missing_skills[:10]:
        st.error(skill)

    st.subheader("🌟 Good Points in Resume")

    good_points = []

    if "@" in resume_text:
        good_points.append("Contact email is present")

    if "project" in resume_text_lower or "projects" in resume_text_lower:
        good_points.append("Projects section is included")

    if "education" in resume_text_lower:
        good_points.append("Education section is available")

    if "experience" in resume_text_lower:
        good_points.append("Experience section is included")

    if len(found_skills) >= 3:
        good_points.append("Good technical skills are mentioned")

    if good_points:
        for point in good_points:
            st.success(point)
    else:
        st.warning("Resume needs more important sections.")

    st.subheader("🛠 What Needs to Change")

    suggestions = []

    if "summary" not in resume_text_lower:
        suggestions.append("Add a professional summary at the top of your resume.")

    if "project" not in resume_text_lower and "projects" not in resume_text_lower:
        suggestions.append("Add project details to show practical experience.")

    if "sql" not in resume_text_lower:
        suggestions.append("Add SQL skill if you are applying for data-related roles.")

    if "power bi" not in resume_text_lower:
        suggestions.append("Add Power BI or dashboard projects for data analyst roles.")

    if "python" not in resume_text_lower:
        suggestions.append("Add Python skill and Python-based projects.")

    if "achievement" not in resume_text_lower:
        suggestions.append("Add achievements with numbers, like improved accuracy by 85% or analyzed 1000+ records.")

    for suggestion in suggestions:
        st.warning(suggestion)

    st.subheader("💼 Recommended Job Roles")

    role_scores = {
        "Data Analyst": ["excel", "sql", "power bi", "python", "data analysis", "data visualization"],
        "Python Developer": ["python", "django", "flask", "api", "sql"],
        "Machine Learning Intern": ["python", "machine learning", "pandas", "numpy", "deep learning"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "Digital Marketing Executive": ["seo", "digital marketing", "content marketing", "google ads"]
    }

    for role, role_skills in role_scores.items():
        matched = 0

        for skill in role_skills:
            if skill in resume_text_lower:
                matched += 1

        percentage = int((matched / len(role_skills)) * 100)

        st.write(f"{role}: {percentage}% match")
        st.progress(percentage)

    st.subheader("✅ Final Review")

    if score >= 75:
        st.success("Your resume is strong. You can apply for relevant job roles.")
    elif score >= 50:
        st.warning("Your resume is average. Add more skills, projects, and achievements.")
    else:
        st.error("Your resume needs improvement. Add important skills, projects, and a professional summary.")