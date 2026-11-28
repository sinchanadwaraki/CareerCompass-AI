import streamlit as st
from datetime import date
from database import create_table, load_goal


def show_placement_dashboard():
    create_table()

    st.title("🎓 Student Placement Dashboard")

    st.write(
        "Track your career preparation and placement readiness "
        "from one place."
    )

    student_name = st.session_state.get(
        "student_name", "Student"
    )

    st.subheader(f"Welcome, {student_name}! 👋")

    # Load saved career goals
    career_names = [
        "Python Developer",
        "Software Developer",
        "Web Developer",
        "AI/ML Engineer",
        "Data Scientist",
        "Cybersecurity Analyst",
        "Cloud Engineer"
    ]

    saved_goals = []

    for career_name in career_names:

        saved_date, completed_milestones = load_goal(
            career_name
        )

        if saved_date:

            saved_goals.append({
                "career": career_name,
                "date": saved_date,
                "milestones": completed_milestones
            })

    # Career goal overview
    st.divider()

    st.subheader("🎯 Your Career Goal Overview")

    if saved_goals:

        total_completed = sum(
            len(goal["milestones"])
            for goal in saved_goals
        )

        total_possible = len(saved_goals) * 8

        overall_progress = (
            total_completed / total_possible
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Saved Goals",
            len(saved_goals)
        )

        col2.metric(
            "Completed Milestones",
            total_completed
        )

        col3.metric(
            "Goal Progress",
            f"{overall_progress * 100:.0f}%"
        )

        st.progress(overall_progress)

        st.write("### 📅 Your Saved Career Goals")

        for goal in saved_goals:

            with st.expander(goal["career"]):

                st.write(
                    f"**Target Date:** {goal['date']}"
                )

                st.write(
                    f"**Completed Milestones:** "
                    f"{len(goal['milestones'])}/8"
                )

                st.write("**Completed Tasks:**")

                if goal["milestones"]:

                    for milestone in goal["milestones"]:
                        st.write(f"✅ {milestone}")

                else:

                    st.write("No milestones completed yet.")

                deadline = date.fromisoformat(goal["date"])

                remaining_days = (
                    deadline - date.today()
                ).days

                if remaining_days > 0:

                    st.info(
                        f"{remaining_days} days remaining "
                        "until your target date."
                    )

                elif remaining_days == 0:

                    st.warning(
                        "Your target completion date is today!"
                    )

                else:

                    st.warning(
                        "Your target completion date has passed."
                    )

    else:

        st.info(
            "You haven't saved any career goals yet. "
            "Visit Career Goal Tracker to create and save one."
        )

    # Career recommendations
    recommendations = st.session_state.get(
        "recommendations", []
    )

    if recommendations:

        best_career = max(
            recommendations,
            key=lambda item: item["score"]
        )

        total_careers = len(recommendations)

        st.divider()

        st.subheader("📊 Your Career Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Careers Suggested",
            total_careers
        )

        col2.metric(
            "Best Match Score",
            f"{best_career['score']}%"
        )

        col3.metric(
            "Top Career",
            best_career["career"]
        )

        # Skill progress
        st.divider()

        st.subheader("📚 Your Skill Development Progress")

        total_skills = 0
        completed_skills = 0

        for career in recommendations:

            missing_skills = career["missing_skills"]

            tracker_key = f"completed_{career['career']}"

            completed = st.session_state.get(
                tracker_key, []
            )

            total_skills += len(missing_skills)

            completed_skills += sum(
                1 for skill in missing_skills
                if skill in completed
            )

        if total_skills > 0:

            progress = completed_skills / total_skills

            st.progress(progress)

            st.write(
                f"{completed_skills} out of "
                f"{total_skills} skill requirements completed"
            )

            st.metric(
                "Overall Skill Progress",
                f"{progress * 100:.0f}%"
            )

        else:

            st.success(
                "You have no missing skills in your recommendations!"
            )

        # Recommended careers
        st.divider()

        st.subheader("💼 Your Recommended Careers")

        for career in recommendations:

            with st.expander(career["career"]):

                st.write(
                    f"**Match Score:** {career['score']}%"
                )

                st.write(
                    "**Skills to Learn:** "
                    + (
                        ", ".join(career["missing_skills"])
                        or "None"
                    )
                )

    else:

        st.info(
            "Visit Career Discovery to generate "
            "personalized career recommendations."
        )

    # Placement preparation
    st.divider()

    st.subheader("🚀 Placement Preparation")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.write("📄 **Resume Analyzer**")
        st.caption("Review and improve your resume.")

    with col2:
        st.write("🎯 **Interview Preparation**")
        st.caption("Practice technical and HR questions.")

    with col3:
        st.write("🤖 **AI Mock Interview**")
        st.caption("Practice answering AI-generated questions.")

    st.success(
        "Keep improving your skills and preparing "
        "for your placement journey!"
    )