
import streamlit as st


def show_interview_prep():

    st.title("🎯 Interview Preparation")

    st.write(
        "Practice technical and HR interview questions "
        "to prepare for placements."
    )

    career = st.selectbox(
        "Choose your target career:",
        [
            "Software Developer",
            "AI/ML Engineer",
            "Data Scientist",
            "Web Developer",
            "Cybersecurity Analyst",
            "Cloud Engineer"
        ]
    )

    category = st.radio(
        "Choose interview type:",
        ["Technical Interview", "HR Interview"],
        horizontal=True
    )

    technical_questions = {
        "Software Developer": [
            ("What is Object-Oriented Programming?",
             "OOP is a programming approach based on objects and classes. Its four main principles are encapsulation, inheritance, polymorphism and abstraction."),
            ("What is the difference between C and Python?",
             "C is a compiled procedural language with manual memory management. Python is a high-level language known for its simple syntax and dynamic typing."),
            ("What is a data structure?",
             "A data structure is a way of organizing and storing data. Examples include arrays, linked lists, stacks, queues and trees.")
        ],
        "AI/ML Engineer": [
            ("What is Artificial Intelligence?",
             "Artificial Intelligence is the ability of machines to perform tasks that normally require human intelligence."),
            ("What is Machine Learning?",
             "Machine Learning is a branch of AI where computers learn patterns from data and make predictions."),
            ("What is supervised learning?",
             "Supervised learning is a machine learning approach where a model learns using labelled training data.")
        ],
        "Data Scientist": [
            ("What is data analysis?",
             "Data analysis is the process of examining data to find useful information and support decisions."),
            ("What is NumPy?",
             "NumPy is a Python library used for numerical calculations and working with multidimensional arrays."),
            ("What is the difference between mean and median?",
             "Mean is the average of values. Median is the middle value when the data is arranged in order.")
        ],
        "Web Developer": [
            ("What is HTML?",
             "HTML is the markup language used to structure content on web pages."),
            ("What is CSS?",
             "CSS is used to style web pages, including colours, layouts and fonts."),
            ("What is JavaScript?",
             "JavaScript is a programming language used to make websites interactive.")
        ],
        "Cybersecurity Analyst": [
            ("What is cybersecurity?",
             "Cybersecurity is the practice of protecting systems, networks and data from digital attacks."),
            ("What is phishing?",
             "Phishing is a cyberattack where attackers trick people into sharing sensitive information."),
            ("What is a firewall?",
             "A firewall monitors and controls network traffic based on security rules.")
        ],
        "Cloud Engineer": [
            ("What is cloud computing?",
             "Cloud computing provides computing resources such as storage and servers over the internet."),
            ("What is AWS?",
             "Amazon Web Services is a cloud platform offering services such as computing, storage and databases."),
            ("What is virtualization?",
             "Virtualization allows multiple virtual computing environments to run on a single physical machine.")
        ]
    }

    hr_questions = [
        ("Tell me about yourself.",
         "Introduce yourself, your education, technical skills, projects and career interests."),
        ("What are your strengths?",
         "Mention strengths such as problem-solving, teamwork, communication or willingness to learn. Give an example."),
        ("Why should we hire you?",
         "Explain how your skills, enthusiasm and willingness to learn can contribute to the organization."),
        ("Where do you see yourself in five years?",
         "Talk about developing your technical skills, gaining experience and taking on greater responsibilities."),
        ("How do you handle challenges?",
         "Explain how you understand a problem, explore solutions and learn from the experience.")
    ]

    st.divider()

    if category == "Technical Interview":

        questions = technical_questions[career]

    else:

        questions = hr_questions

    st.subheader(f"{category} Questions")

    for number, item in enumerate(questions, start=1):

        question, answer = item

        with st.expander(f"Question {number}: {question}"):

            st.write("### Sample Answer")

            st.write(answer)

    st.divider()

    st.subheader("Practice Tip")

    st.info(
        "Try answering each question yourself before "
        "opening the sample answer. Explain concepts "
        "in your own words and use examples whenever possible."
    )
