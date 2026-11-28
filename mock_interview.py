
import streamlit as st
from ai_assistant import get_career_response


def show_mock_interview():

    st.title("🤖 AI-Powered Mock Interview")

    st.write(
        "Practice real-world interview questions "
        "and receive AI-powered feedback."
    )

    career = st.selectbox(
        "Select your target career:",
        [
            "Software Developer",
            "AI/ML Engineer",
            "Data Scientist",
            "Web Developer",
            "Cybersecurity Analyst",
            "Cloud Engineer"
        ]
    )

    interview_type = st.selectbox(
        "Select interview type:",
        ["Technical Interview", "HR Interview"]
    )

    if "mock_question" not in st.session_state:
        st.session_state.mock_question = ""

    if "mock_answer" not in st.session_state:
        st.session_state.mock_answer = ""

    if "mock_feedback" not in st.session_state:
        st.session_state.mock_feedback = ""

    if "mock_started" not in st.session_state:
        st.session_state.mock_started = False

    if st.button("Start Mock Interview"):

        prompt = f"""
        Generate ONE beginner-friendly {interview_type}
        interview question for a student preparing for
        the role of {career}.

        Return only the interview question.
        Do not provide the answer.
        """

        with st.spinner("Generating your interview question..."):
            question = get_career_response(prompt)

        st.session_state.mock_question = question
        st.session_state.mock_answer = ""
        st.session_state.mock_feedback = ""
        st.session_state.mock_started = True

    if st.session_state.mock_started:

        st.divider()

        st.subheader("Your Interview Question")

        st.info(st.session_state.mock_question)

        answer = st.text_area(
            "Type your answer here:",
            value=st.session_state.mock_answer,
            height=150,
            key="mock_answer_input"
        )

        if st.button("Submit Answer"):

            if not answer.strip():

                st.warning("Please enter your answer first.")

            else:

                evaluation_prompt = f"""
                You are an experienced interview evaluator.

                Career: {career}
                Interview Type: {interview_type}

                Interview Question:
                {st.session_state.mock_question}

                Student Answer:
                {answer}

                Evaluate the student's answer.

                Give feedback in this format:

                1. Score out of 10
                2. What was good about the answer
                3. What needs improvement
                4. A better sample answer
                5. One tip for the next interview

                Be encouraging and beginner-friendly.
                Do not give a high score unless the answer
                actually demonstrates understanding.
                """

                with st.spinner("AI is evaluating your answer..."):

                    feedback = get_career_response(
                        evaluation_prompt
                    )

                st.session_state.mock_feedback = feedback
                st.session_state.mock_answer = answer

        if st.session_state.mock_feedback:

            st.divider()

            st.subheader("📊 Your Interview Feedback")

            st.write(st.session_state.mock_feedback)

        if st.button("Try Another Question"):

            st.session_state.mock_started = False
            st.session_state.mock_question = ""
            st.session_state.mock_answer = ""
            st.session_state.mock_feedback = ""

            st.rerun()
