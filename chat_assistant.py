
import streamlit as st
from ai_assistant import get_career_response


def show_feedback(message_index):

    if "chat_feedback" not in st.session_state:
        st.session_state.chat_feedback = {}

    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button(
            "👍 Helpful",
            key=f"helpful_{message_index}"
        ):
            st.session_state.chat_feedback[message_index] = "Helpful"

    with col2:
        if st.button(
            "👎 Not helpful",
            key=f"not_helpful_{message_index}"
        ):
            st.session_state.chat_feedback[message_index] = "Not helpful"

    feedback = st.session_state.chat_feedback.get(message_index)

    if feedback:
        st.caption(f"Your feedback: {feedback}")


def show_chat_assistant():

    st.title("🤖 CareerCompass AI")

    st.markdown(
        """
        ### Your Personal AI Career Mentor 🎯

        Get guidance on:
        - Career choices and career paths
        - Programming and technical skills
        - Internships and placements
        - Resume building and interviews
        - Projects and learning roadmaps

        **Ask a question and let's plan your future!**
        """
    )

    st.divider()

    # Initialize chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    if "chat_feedback" not in st.session_state:
        st.session_state.chat_feedback = {}

    # Clear chat button
    col1, col2 = st.columns([4, 1])

    with col2:
        if st.button("🗑️ Clear Chat"):
            st.session_state.chat_messages = []
            st.session_state.chat_feedback = {}
            st.rerun()
    
    # Download chat conversation
    if st.session_state.chat_messages:

        chat_text = ""

        for message in st.session_state.chat_messages:

            role = (
                "You"
                if message["role"] == "user"
                else "CareerCompass AI"
            )

            chat_text += (
                f"{role}:\n"
                f"{message['content']}\n\n"
            )

        st.download_button(
            label="⬇️ Download Chat",
            data=chat_text,
            file_name="CareerCompass_Chat.txt",
            mime="text/plain",
            use_container_width=True
        )

    # Quick questions
    suggested_question = None

    if not st.session_state.chat_messages:

        st.info(
            "👋 Hello! I'm CareerCompass AI. "
            "How can I help you with your career today?"
        )

        st.markdown("### 💡 Try asking me:")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("💻 Become a Software Developer"):
                suggested_question = (
                    "How can I become a software developer?"
                )

            if st.button("📚 Python Learning Roadmap"):
                suggested_question = (
                    "Give me a Python learning roadmap."
                )

        with col2:
            if st.button("🎯 Best Career for CSE"):
                suggested_question = (
                    "Which career is best for CSE students?"
                )

            if st.button("🏢 Placement Preparation"):
                suggested_question = (
                    "How can I prepare for campus placements?"
                )

    # Display previous messages
    for index, message in enumerate(st.session_state.chat_messages):

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message["role"] == "assistant":
                show_feedback(index)

    # Chat input
    typed_question = st.chat_input(
        "Ask your career-related question..."
    )

    question = suggested_question or typed_question

    if question:

        # Save student question
        st.session_state.chat_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        # Generate AI response
        assistant_index = len(st.session_state.chat_messages)

        with st.chat_message("assistant"):

            with st.spinner("CareerCompass AI is thinking..."):

                response = get_career_response(
                    question,
                    st.session_state.chat_messages
                )

            st.markdown(response)

            # Save AI response
            st.session_state.chat_messages.append({
                "role": "assistant",
                "content": response
            })

            show_feedback(assistant_index)
