
import streamlit as st


def show_career_comparison(recommendations):

    st.subheader("Compare Your Career Options")

    if not recommendations:
        st.info("Please generate career recommendations first.")
        return

    career_names = [
        career["career"] for career in recommendations
    ]

    selected_careers = st.multiselect(
        "Select careers you want to compare:",
        career_names,
        default=career_names[:2]
    )

    if len(selected_careers) < 2:
        st.warning("Please select at least two careers to compare.")
        return

    comparison_data = []

    for career in recommendations:

        if career["career"] in selected_careers:

            comparison_data.append({
                "Career": career["career"],
                "Match Score": f"{career['score']}%",
                "Skills You Have": ", ".join(
                    career["matched_skills"]
                ) or "None",
                "Skills to Learn": ", ".join(
                    career["missing_skills"]
                ) or "None"
            })

    st.write("### Career Comparison")

    st.table(comparison_data)

    best_career = max(
        [
            career for career in recommendations
            if career["career"] in selected_careers
        ],
        key=lambda item: item["score"]
    )

    st.success(
        f"Your highest matching career is "
        f"{best_career['career']} "
        f"with a {best_career['score']}% match!"
    )
