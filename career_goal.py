import streamlit as st
from datetime import date
from database import create_table, save_goal, load_goal


def show_career_goal_tracker():

    create_table()

    st.title("🎯 Career Goal Tracker")

    st.write(
        "Set your career goal, complete learning milestones "
        "and monitor your career preparation progress."
    )

    st.divider()

    career_milestones = {

        "Python Developer": [
            "Learn Python fundamentals",
            "Understand OOP concepts",
            "Learn file handling and exception handling",
            "Learn SQL and databases",
            "Learn Flask or Django",
            "Understand REST APIs",
            "Build 3 Python projects",
            "Prepare for Python interviews"
        ],

        "Software Developer": [
            "Learn C, C++ or Java fundamentals",
            "Understand data structures and algorithms",
            "Learn OOP concepts",
            "Learn DBMS and SQL",
            "Understand operating systems",
            "Learn Git and GitHub",
            "Build software projects",
            "Practice coding interviews"
        ],

        "Web Developer": [
            "Learn HTML",
            "Learn CSS",
            "Learn JavaScript",
            "Learn React",
            "Learn Node.js",
            "Understand databases",
            "Build a full-stack website",
            "Deploy a website"
        ],

        "AI/ML Engineer": [
            "Learn Python fundamentals",
            "Learn mathematics and statistics",
            "Learn NumPy and Pandas",
            "Understand machine learning",
            "Learn data visualization",
            "Explore deep learning",
            "Build AI/ML projects",
            "Practice ML interviews"
        ],

        "Data Scientist": [
            "Learn Python",
            "Learn statistics and probability",
            "Learn NumPy and Pandas",
            "Learn SQL",
            "Learn data visualization",
            "Understand machine learning",
            "Build data analysis projects",
            "Create a data science portfolio"
        ],

        "Cybersecurity Analyst": [
            "Learn computer networking",
            "Understand operating systems",
            "Learn Linux fundamentals",
            "Understand cybersecurity basics",
            "Learn ethical hacking fundamentals",
            "Explore network security tools",
            "Practice security labs",
            "Prepare for cybersecurity certifications"
        ],

        "Cloud Engineer": [
            "Learn Linux fundamentals",
            "Understand computer networking",
            "Learn cloud computing basics",
            "Explore AWS, Azure or Google Cloud",
            "Learn Docker fundamentals",
            "Understand CI/CD",
            "Build cloud projects",
            "Prepare for cloud certifications"
        ]
    }

    selected_career = st.selectbox(
        "Choose your target career",
        list(career_milestones.keys()),
        key="career_goal_selection"
    )

    # Load saved information
    saved_date, saved_milestones = load_goal(selected_career)

    # Target date
    default_date = (
        date.fromisoformat(saved_date)
        if saved_date
        else date.today()
    )

    target_date = st.date_input(
        "Set your target completion date",
        value=default_date,
        key=f"career_date_{selected_career}"
    )

    st.divider()

    st.subheader(
        f"📚 {selected_career} Learning Milestones"
    )

    milestones = career_milestones[selected_career]

    completed_count = 0

    for index, milestone in enumerate(milestones):

        checkbox_key = (
            f"{selected_career}_milestone_{index}"
        )

        if checkbox_key not in st.session_state:
            st.session_state[checkbox_key] = (
                milestone in saved_milestones
            )

        completed = st.checkbox(
            milestone,
            key=checkbox_key
        )

        if completed:
            completed_count += 1

    total_milestones = len(milestones)

    progress = completed_count / total_milestones

    progress_percentage = int(progress * 100)

    st.divider()

    st.subheader("📊 Your Career Progress")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Completed",
        f"{completed_count}/{total_milestones}"
    )

    col2.metric(
        "Progress",
        f"{progress_percentage}%"
    )

    col3.metric(
        "Remaining",
        total_milestones - completed_count
    )

    st.progress(progress)

    # Save progress
    if st.button("💾 Save My Progress"):

        completed_milestones = [
            milestones[index]
            for index in range(total_milestones)
            if st.session_state[
                f"{selected_career}_milestone_{index}"
            ]
        ]

        save_goal(
            selected_career,
            target_date.isoformat(),
            completed_milestones
        )

        st.success(
            "Your career goal and progress have been saved!"
        )

    if progress_percentage == 100:

        st.success(
            "🎉 Congratulations! You completed all milestones!"
        )

    elif progress_percentage >= 50:

        st.info(
            "Great progress! Keep working towards your career goal."
        )

    else:

        st.info(
            "Keep learning! Every completed milestone brings "
            "you closer to your career goal."
        )

    st.divider()

    st.caption(f"Target career: {selected_career}")

    st.caption(
        f"Target completion date: {target_date.strftime('%d %B %Y')}"
    )