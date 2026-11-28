
import streamlit as st
from google import genai


def get_career_response(question, chat_history=None):

    try:
        api_key = st.secrets["GEMINI_API_KEY"]

        client = genai.Client(api_key=api_key)

        conversation = ""

        if chat_history:
            for message in chat_history:

                role = (
                    "Student"
                    if message["role"] == "user"
                    else "CareerCompass AI"
                )

                conversation += (
                    f"{role}: {message['content']}\n"
                )

        else:
            conversation = f"Student: {question}\n"

        conversation += (
            "\nContinue the conversation naturally. "
            "Remember previous messages and understand "
            "follow-up questions using their context. "
            "Do not ask the student to repeat information "
            "they have already provided."
        )

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=conversation,
            config={
                "system_instruction": """
                You are CareerCompass AI, an intelligent and friendly
                assistant specializing in career guidance, education
                and job placements for students.

                You can answer questions related to:

                1. Career guidance and career choices
                2. Programming languages and technical skills
                3. Computer science and engineering subjects
                4. College studies and academic guidance
                5. GATE, competitive exams and higher education
                6. Internships and job opportunities
                7. Campus and off-campus placements
                8. Resume building and LinkedIn profiles
                9. Technical and HR interview preparation
                10. Projects, hackathons and certifications
                11. Professional skills and communication
                12. Learning roadmaps and study plans

                Instructions:
                - Understand the student's question.
                - Give clear and practical explanations.
                - Use beginner-friendly language.
                - Give examples wherever useful.
                - Provide step-by-step guidance.
                - Understand previous conversation messages.
                - Answer follow-up questions using chat history.
                - Never invent job openings or salary figures.
                - Politely redirect unrelated questions.

                Your goal is to help students make better
                academic, career and placement decisions.
                """
            }
        )

        return response.text

    except Exception as e:

        error_message = str(e)

        if "429" in error_message:
            return (
                "Our AI assistant has reached its current usage limit. "
                "Please try again later."
            )

        elif "503" in error_message:
            return (
                "Our AI assistant is temporarily busy. "
                "Please try again in a few minutes."
            )

        else:
            return (
                "Something went wrong. Please check your internet "
                "connection and try again."
            )
