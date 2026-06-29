import streamlit as st
import os
from resume_engine import create_ats_resume
from agents import run_alpha_workflow

st.set_page_config(page_title="ALPHA AI", page_icon="🚀")

# Sidebar for API Keys
with st.sidebar:
    st.title("Settings")
    api_key = st.text_input("OpenAI API Key", type="password")
    st.info("ALPHA uses AI Agents to find legitimate jobs and craft resumes.")

st.title("ALPHA.01: AI Job Search")

tabs = st.tabs(["📄 ATS Resume Maker", "🔥 Job Swiper"])

with tabs[0]:
    st.header("Build an ATS-Friendly Resume")
    with st.form("resume_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        linkedin = st.text_input("LinkedIn URL")
        summary = st.text_area("Summary")
        experience = st.text_area("Experience (Company, Role, Dates, Bullets)")
        skills = st.text_area("Skills (Python, AI, React, etc.)")
        
        if st.form_submit_button("Generate Resume"):
            data = {
                "name": name, "email": email, "phone": phone, 
                "linkedin": linkedin, "summary": summary, 
                "experience": experience, "skills": skills
            }
            file_path = create_ats_resume(data)
            with open(file_path, "rb") as f:
                st.download_button("Download Resume", f, file_name="Alpha_ATS_Resume.pdf")

with tabs[1]:
    if not api_key:
        st.warning("Please enter your OpenAI API Key in the sidebar to use the Job Swiper.")
    else:
        # Mock Jobs for demonstration
        jobs = [
            {"title": "AI Engineer", "company": "TechCorp", "desc": "Looking for Python/LLM experts."},
            {"title": "Frontend Developer", "company": "WebFlow", "desc": "React and Tailwind CSS specialist."},
            {"title": "Agentic AI Researcher", "company": "AlphaLab", "desc": "Building autonomous AI agents."}
        ]

        if 'job_idx' not in st.session_state:
            st.session_state.job_idx = 0

        if st.session_state.job_idx < len(jobs):
            job = jobs[st.session_state.job_idx]
            
            st.subheader(f"{job['title']} @ {job['company']}")
            st.write(job['desc'])
            
            col1, col2 = st.columns(2)
            with col1:
                if st.button("❌ Skip"):
                    st.session_state.job_idx += 1
                    st.rerun()
            with col2:
                if st.button("✅ Apply with AI Agent"):
                    with st.spinner("AI Agent is analyzing job legitimacy..."):
                        result = run_alpha_workflow(api_key, job['desc'], "User with Python and AI Agent skills")
                        st.success("AI Agent Approved Application!")
                        st.write(result)
                        # Here you would trigger the actual application logic
        else:
            st.write("No more jobs in your area! Check back later.")