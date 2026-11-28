
import streamlit as st
from comparison import show_career_comparison
from matching import recommend_careers
from roadmap import generate_roadmap
from ai_assistant import get_career_response
from report_generator import create_career_report
from skill_tracker import show_skill_tracker
from interview_prep import show_interview_prep
from mock_interview import show_mock_interview
from resume_analyzer import show_resume_analyzer
from placement_dashboard import show_placement_dashboard
from design import apply_custom_design
from chat_assistant import show_chat_assistant
from career_goal import show_career_goal_tracker

# Page configuration
st.set_page_config(
    page_title="CareerCompass AI",
    page_icon="🎯",
    layout="wide"
)
apply_custom_design()

# Store recommendations between page changes
if "recommendations" not in st.session_state:
    st.session_state.recommendations = []

if "student_name" not in st.session_state:
    st.session_state.student_name = ""


# Sidebar navigation

st.sidebar.title("🎯 CareerCompass AI")
st.sidebar.write("Your Personal Career Guide")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Placement Dashboard",
        "Career Discovery",
        "AI Career Assistant",
        "Learning Roadmap",
        "Career Comparison",
        "Skill Progress Tracker",
        "Career Goal Tracker",
        "Interview Preparation",
        "AI Mock Interview",
        "AI Resume Analyzer"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Discover your strengths and plan your future."
)

st.sidebar.divider()
st.sidebar.info(
    "Discover your strengths and plan your future."
)


# HOME PAGE
if page == "Home":

    if st.session_state.student_name:
        st.title(f"🎯 Welcome, {st.session_state.student_name}!")
    else:
        st.title("🎯 Welcome to CareerCompass AI")

    st.subheader("Discover Your Career. Build Your Future.")

    st.markdown("""
    Welcome to **CareerCompass AI** — your personal AI-powered
    career guidance platform.

    Explore career opportunities, identify skill gaps,
    prepare for interviews and create a roadmap towards
    your dream career.
    """)

    st.divider()

    st.header("🚀 Your Career Journey Starts Here")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Career Guidance", "AI Powered")
        st.caption("Discover careers that match your skills.")

    with col2:
        st.metric("Learning Support", "Personalized")
        st.caption("Build skills with structured roadmaps.")

    with col3:
        st.metric("Interview Preparation", "Smart Practice")
        st.caption("Improve your confidence before interviews.")

    st.divider()

    st.header("✨ Explore CareerCompass Features")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("🎯 Career Discovery")
            st.write("Find suitable careers based on your skills and interests.")

        with st.container(border=True):
            st.subheader("📚 Learning Roadmap")
            st.write("Get a step-by-step plan to develop missing skills.")

        with st.container(border=True):
            st.subheader("📊 Skill Progress Tracker")
            st.write("Track your learning progress and completed skills.")

        with st.container(border=True):
            st.subheader("📄 AI Resume Analyzer")
            st.write("Review your resume and identify areas to improve.")

    with col2:
        with st.container(border=True):
            st.subheader("🤖 AI Career Assistant")
            st.write("Get answers to your career and study-related questions.")

        with st.container(border=True):
            st.subheader("⚖️ Career Comparison")
            st.write("Compare career options and their required skills.")

        with st.container(border=True):
            st.subheader("🎤 AI Mock Interview")
            st.write("Practice interviews and receive AI feedback.")

        with st.container(border=True):
            st.subheader("💼 Placement Dashboard")
            st.write("View your career recommendations and preparation progress.")

    st.divider()

    st.success(
        "💡 Start your journey today! Select Career Discovery "
        "from the navigation menu."
    )


# CAREER DISCOVERY PAGE
elif page == "Career Discovery":

    st.title("🎯 Career Discovery")

    st.markdown("""
    Discover career paths that match your interests,
    education and current technical skills.
    """)

    st.divider()

    with st.container(border=True):

        st.subheader("👤 Student Information")

        name = st.text_input("Enter your name")

        education = st.selectbox(
            "Select your current education",
            [
                "1st Year",
                "2nd Year",
                "3rd Year",
                "4th Year",
                "Graduate"
            ]
        )

        st.divider()

        st.subheader("💡 Your Interests")

        interests = st.multiselect(
            "Select your interests",
            [
                "Programming",
                "Artificial Intelligence",
                "Data Science",
                "Cybersecurity",
                "Web Development",
                "Cloud Computing"
            ]
        )

        st.divider()

        st.subheader("💻 Your Current Skills")

        skills = st.multiselect(
            "Select your current skills",
            [
                "Python",
                "C",
                "C++",
                "Java",
                "HTML",
                "CSS",
                "JavaScript",
                "SQL"
            ]
        )

        st.divider()

        if st.button("🚀 Explore My Career", use_container_width=True):

            if name.strip() and interests:

                st.session_state.student_name = name

                st.session_state.recommendations = (
                    recommend_careers(skills, interests)
                )

                st.success(f"Welcome, {name}!")

                st.write("Education:", education)
                st.write("Interests:", interests)
                st.write("Skills:", skills)

            else:
                st.warning(
                    "Please enter your name and select your interests."
                )

    # Display recommendations
    if st.session_state.recommendations:

        st.divider()
        st.header("Your Career Recommendations")

        for item in st.session_state.recommendations:

            st.subheader(item["career"])

            st.metric(
                "Career Match",
                str(item["score"]) + "%"
            )

            st.write(item["description"])
            st.write("Matching skills:", item["matched_skills"])
            st.write("Skills to learn:", item["missing_skills"])

            st.divider()


# AI CAREER ASSISTANT PAGE
elif page == "AI Career Assistant":

    st.title("🤖 AI Career Assistant")

    st.markdown("""
    Your personal AI career guide is here!

    Ask questions about programming, career choices,
    internships, placements and learning roadmaps.
    """)

    st.divider()

    show_chat_assistant()
# LEARNING ROADMAP PAGE
elif page == "Learning Roadmap":

    st.title("📚 Personalized Learning Roadmap")

    st.write(
        "Explore the skills you need to develop "
        "for your recommended careers."
    )

    if st.session_state.recommendations:

        for item in st.session_state.recommendations:

            st.subheader(item["career"])

            roadmap = generate_roadmap(item["missing_skills"])

            if roadmap:

                for step, task in enumerate(roadmap, start=1):

                    st.write(f"Step {step}: {task['skill']}")
                    st.write(task["action"])

            else:
                st.success(
                    "You already have all the listed required skills!"
                )

            st.divider()

        st.subheader("Download Your Career Report")

        pdf_file = create_career_report(
            st.session_state.student_name,
            st.session_state.recommendations
        )

        with open(pdf_file, "rb") as file:

            st.download_button(
                label="📄 Download Career Report",
                data=file,
                file_name="CareerCompass_Career_Report.pdf",
                mime="application/pdf"
            )

    else:
        st.info(
            "Please visit Career Discovery first "
            "and generate your career recommendations."
        )


# CAREER COMPARISON PAGE
elif page == "Career Comparison":

    st.title("⚖️ Career Comparison")

    if st.session_state.recommendations:

        show_career_comparison(
            st.session_state.recommendations
        )

    else:
        st.info("Please visit Career Discovery first and generate recommendations.")


# SKILL PROGRESS TRACKER PAGE
elif page == "Skill Progress Tracker":

    # Skill tracker heading is displayed inside skill_tracker.py
    if st.session_state.recommendations:

        show_skill_tracker(
            st.session_state.recommendations
        )

    else:
        st.info("Please visit Career Discovery first and generate recommendations.")


# INTERVIEW PREPARATION PAGE
elif page == "Career Goal Tracker":
    show_career_goal_tracker()
elif page == "Interview Preparation":

    show_interview_prep()


# AI MOCK INTERVIEW PAGE
elif page == "AI Mock Interview":

    show_mock_interview()


# AI RESUME ANALYZER PAGE
elif page == "AI Resume Analyzer":

    show_resume_analyzer()


# PLACEMENT DASHBOARD PAGE
elif page == "Placement Dashboard":

    show_placement_dashboard()


# Footer
st.divider()

st.caption(
    "CareerCompass AI | Your Career Discovery Partner"
)
