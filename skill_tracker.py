
import streamlit as st


def show_skill_tracker(recommendations):

    st.title("📊 Skill Progress Tracker")

    if not recommendations:
        st.info("Generate career recommendations first.")
        return

    career_names = [
        career["career"] for career in recommendations
    ]

    selected_career = st.selectbox(
        "Choose a career:",
        career_names
    )

    career = next(
        item for item in recommendations
        if item["career"] == selected_career
    )

    missing_skills = career["missing_skills"]

    if not missing_skills:
        st.success("You already have all the listed skills!")
        return

    tracker_key = f"completed_{selected_career}"

    if tracker_key not in st.session_state:
        st.session_state[tracker_key] = []

    st.write("### Skills to Learn")

    for skill in missing_skills:

        is_completed = skill in st.session_state[tracker_key]

        checked = st.checkbox(
            skill,
            value=is_completed,
            key=f"{selected_career}_{skill}"
        )

        if checked and skill not in st.session_state[tracker_key]:
            st.session_state[tracker_key].append(skill)

        elif not checked and skill in st.session_state[tracker_key]:
            st.session_state[tracker_key].remove(skill)

    completed_count = len(st.session_state[tracker_key])
    total_count = len(missing_skills)

    progress = completed_count / total_count

    st.write("### Your Learning Progress")

    st.progress(progress)

    st.write(
        f"{completed_count} out of {total_count} skills completed"
    )

    st.metric(
        "Completion Percentage",
        f"{progress * 100:.0f}%"
    )

    if completed_count == total_count:
        st.success("🎉 Congratulations! You completed all skills!")
    else:
        st.info(
            f"{total_count - completed_count} skills remaining. Keep learning!"
        )
