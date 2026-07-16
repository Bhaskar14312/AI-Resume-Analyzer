import streamlit as st
import PyPDF2

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# ------------------ CSS (PREMIUM UI) ------------------
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
}

/* Title */
.title {
    font-size: 42px;
    font-weight: bold;
    color: #ff4b4b;
    text-align: center;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #cbd5f5;
    margin-bottom: 20px;
}

/* Card */
.card {
    background: rgba(255, 255, 255, 0.05);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    box-shadow: 0 0 20px rgba(0,0,0,0.5);
    margin-bottom: 20px;
}

/* Button */
.stButton>button {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
    border: none;
}

.stButton>button:hover {
    background-color: #ff1a1a;
}

/* Text area */
textarea {
    background-color: #111827 !important;
    color: white !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.markdown('<p class="title">📄 AI Resume Analyzer</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">🚀 Smart Resume Screening System using AI</p>', unsafe_allow_html=True)

# ------------------ FEATURES SECTION ------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("🚀 Features")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("📄 PDF Parsing")
    st.write("Extracts text from resumes")

with col2:
    st.write("🧠 AI Skill Detection")
    st.write("Identifies key technical skills")

with col3:
    st.write("📊 Smart Scoring")
    st.write("Generates resume score")

st.markdown('</div>', unsafe_allow_html=True)

# ------------------ UPLOAD SECTION ------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("📤 Upload Resume")
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

st.markdown('</div>', unsafe_allow_html=True)

# ------------------ FUNCTION ------------------
def extract_text_from_pdf(file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text

# ------------------ PROCESS ------------------
if uploaded_file is not None:

    pdf_text = extract_text_from_pdf(uploaded_file)

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📜 Edit Resume Text")
    resume_text = st.text_area("", pdf_text, height=200)
    st.markdown('</div>', unsafe_allow_html=True)

    if st.button("🔍 Analyze Resume"):

        # Keywords
        keywords = [
            "python", "machine learning", "ai", "data science",
            "sql", "java", "c", "cplusplus",
            "deep learning", "html", "css", "javascript"
        ]

        # Clean text
        clean_text = resume_text.lower()
        clean_text = clean_text.replace(",", " ")
        clean_text = clean_text.replace("\n", " ")
        clean_text = clean_text.replace("c++", "cplusplus")
        clean_text = clean_text.replace("java script", "javascript")

        # Skill matching
        found_skills = []
        missing_skills = []

        for skill in keywords:
            if skill in clean_text:
                found_skills.append(skill.title())
            else:
                missing_skills.append(skill.title())

        # Score
        total_skills = len(keywords)
        score = int((len(found_skills) / total_skills) * 100)

        # ------------------ RESULT UI ------------------
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 Analysis Report")

        col1, col2 = st.columns(2)

        with col1:
            st.success(f"✅ Score: {score}%")
            st.write("### 💡 Skills Found")
            for s in found_skills:
                st.write("✔️", s)

        with col2:
            st.warning("⚠️ Missing Skills")
            for s in missing_skills[:6]:
                st.write("❌", s)

        st.markdown('</div>', unsafe_allow_html=True)

        # Feedback
        if score < 40:
            st.error("❗ Improve your resume significantly")
        elif score < 70:
            st.info("⚡ Good, but can improve")
        else:
            st.success("🔥 Excellent Resume!")
