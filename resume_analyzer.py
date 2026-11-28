
import streamlit as st
from ai_assistant import get_career_response


def show_resume_analyzer():

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload or paste your resume details and get "
        "AI-powered suggestions to improve it."
    )

    target_role = st.selectbox(
        "Select your target job role:",
        [
            "Software Developer",
            "AI/ML Engineer",
            "Data Scientist",
            "Web Developer",
            "Cybersecurity Analyst",
            "Cloud Engineer"
        ]
    )

    resume_text = st.text_area(
        "Paste your resume content here:",
        height=250,
        placeholder=(
            "Paste your resume including education, "
            "skills, projects, internships and experience..."
        )
    )

    if st.button("Analyze My Resume"):

        if not resume_text.strip():

            st.warning("Please paste your resume first.")

        else:

            prompt = f"""
            You are an experienced technical recruiter
            and resume reviewer.

            Target Job Role: {target_role}

            Resume Content:
            {resume_text}

            Analyze this resume for the selected job role.

            Give your review in the following format:

            1. Overall Resume Assessment
            2. Estimated ATS Readiness Score out of 100
            3. Strong Points
            4. Missing Skills
            5. Weak Sections
            6. Suggestions to Improve
            7. Project Recommendations
            8. Final Recommendations

            Be practical, honest and beginner-friendly.

            Do not invent qualifications or experience.
            Clearly explain that the ATS score is an estimate,
            not a score from an actual ATS system.
            """

            with st.spinner("AI is analyzing your resume..."):

                result = get_career_response(prompt)

            st.divider()

            st.subheader("📊 Resume Analysis")

            st.write(result)


    st.divider()

    st.info(
        "Tip: Include your education, technical skills, "
        "projects and internships for a more useful review. "
        "Remove personal contact details before pasting."
    )
