import streamlit as st

from src.pdf_reader import extract_pdf_text

from src.analyzer import analyze_resume

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")


st.title("🤖 AI Resume Analyzer")


st.write("""
Upload resume and compare it with your dream job role.
""")


uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])


target_role = st.text_input(
    "🎯 Enter Target Job Role", placeholder="Example: AI Engineer"
)


if uploaded_file:

    resume_text = extract_pdf_text(uploaded_file)

    st.success("Resume uploaded successfully")

    if st.button("Analyze Resume 🚀"):

        if not target_role:

            st.warning("Please enter target role")

        else:

            with st.spinner("AI analyzing resume..."):

                result = analyze_resume(resume_text, target_role)

            st.markdown(result)
