import streamlit as st
import pdfplumber

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

# Sidebar
st.sidebar.title("📋 Project Menu")

st.sidebar.markdown("""
### 📄 AI Resume Analyzer

### Features

✅ Resume Upload  

✅ Skill Detection  

✅ Resume Score  

✅ Recommended Roles  

✅ Course Suggestions  

✅ Profile Analysis
""")

st.write("Upload your resume and get career recommendations")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF only)",
    type=["pdf"]
)

skills_list = [
    "python",
    "java",
    "sql",
    "machine learning",
    "excel",
    "html",
    "css",
    "javascript",
    "power bi",
    "pandas",
    "deep learning",
    "tableau",
    "numpy"
]

if uploaded_file is not None:

    text = ""

    # Read PDF
    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    st.success("Resume uploaded successfully ✅")

    # Resume Summary
    st.subheader("Resume Summary")

    words = text.split()
    summary = " ".join(words[:80])

    st.write(summary + "...")

    # Skill Detection
    text = text.lower()

    detected_skills = []

    for skill in skills_list:

        if skill in text:
            detected_skills.append(skill)

    st.subheader("Detected Skills")

    if detected_skills:

        for skill in detected_skills:
            st.success(f"✅ {skill.title()}")

    else:
        st.warning("No skills detected")

    # Resume Score

    score = len(detected_skills) * 10

    if score > 100:
        score = 100

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Skills Detected",
            len(detected_skills)
        )

    with col2:

        st.metric(
            "Resume Score",
            f"{score}/100"
        )

    st.progress(score)

    # Recommended Roles

    st.subheader("💼 Recommended Roles")

    roles = []
    missing_skills = []

    if (
        "python" in detected_skills
        and "sql" in detected_skills
    ):

        roles.append("Data Analyst")

    if (
        "python" in detected_skills
        and "machine learning" in detected_skills
    ):

        roles.append("Data Scientist")

    if (
        "python" in detected_skills
    ):

        roles.append("Python Developer")

    if (
        "java" in detected_skills
    ):

        roles.append("Java Developer")

    if roles:

        for role in roles:

            st.success(f"✅ {role}")

    else:

        st.warning(
            "No suitable role detected"
        )

    # Missing skills for Data field

    if "power bi" not in detected_skills:
        missing_skills.append("Power BI")

    if "machine learning" not in detected_skills:
        missing_skills.append("Machine Learning")

    if "tableau" not in detected_skills:
        missing_skills.append("Tableau")

    # Missing Skills

    if missing_skills:

        st.subheader("⚠️ Missing Skills")

        for skill in missing_skills:
            st.warning(skill)

    # Course Recommendations only if needed

    if missing_skills:

        st.subheader("📚 Recommended Courses")

        course_recommendations = {

            "Machine Learning":
            "Machine Learning Basics",

            "Power BI":
            "Power BI for Beginners",

            "Tableau":
            "Tableau Complete Course"
        }

        for skill in missing_skills:

            if skill in course_recommendations:

                st.info(
                    f"For {skill}: {course_recommendations[skill]}"
                )

    # Profile Analysis

    st.subheader("📊 Profile Analysis")

    strengths = []

    if "python" in detected_skills:
        strengths.append(
            "Python Programming"
        )

    if "sql" in detected_skills:
        strengths.append(
            "Database Skills"
        )

    if "machine learning" in detected_skills:
        strengths.append(
            "AI / ML Knowledge"
        )

    st.write("### 🏆 Strengths")

    for item in strengths:

        st.success(item)

    # Only show improvement section if skills missing

    if missing_skills:

        st.write(
            "### 📈 Areas to Improve"
        )

        for skill in missing_skills:

            st.warning(
                f"Learn {skill}"
            )

    else:

        st.success(
            "🎉 Excellent profile balance! No improvement suggestions needed."
        )

        st.balloons()