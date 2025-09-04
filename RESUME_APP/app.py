# app.py
import streamlit as st
from backend import generate_outputs
from file_utils import read_resume_file

st.set_page_config(page_title="AI Resume & Cover Letter", layout="centered")
st.title("AI-Powered Resume & Cover Letter Generator")

resume_file = st.file_uploader("Upload Resume (PDF/DOCX/TXT)", type=["pdf", "docx", "txt"])
resume_text_manual = st.text_area("Or paste your resume text")
job_desc = st.text_area("Paste Job Description")
tone = st.selectbox("Tone", ["Professional", "Confident", "Friendly", "Formal", "Concise"])

if st.button("Generate"):
    resume_text = read_resume_file(resume_file) if resume_file else resume_text_manual.strip()
    if not resume_text:
        st.warning("Upload or paste your resume")
    elif not job_desc.strip():
        st.warning("Paste a job description")
    else:
        with st.spinner("Generating..."):
            tailored, cover, raw = generate_outputs(resume_text, job_desc, tone)

        st.subheader("🎯 Tailored Resume")
        st.write(tailored)
        st.download_button("Download Resume", tailored, file_name="tailored_resume.txt")

        st.subheader("✉️ Cover Letter")
        st.write(cover)
        st.download_button("Download Cover Letter", cover, file_name="cover_letter.txt")

        with st.expander("Raw Output (debug)"):
            st.code(raw)
