
def generate_roadmap(missing_skills):

    learning_resources = {
        "Python": "Learn Python basics and practice coding.",
        "Java": "Study Java fundamentals and OOP concepts.",
        "C++": "Learn C++ programming and data structures.",
        "HTML": "Learn HTML and webpage structure.",
        "CSS": "Learn CSS and responsive web design.",
        "JavaScript": "Learn JavaScript and frontend development.",
        "SQL": "Learn database queries and management.",
        "Machine Learning": "Study machine learning algorithms.",
        "Mathematics": "Improve algebra, probability and statistics.",
        "Statistics": "Learn statistical analysis and probability.",
        "Linux": "Practice Linux commands and administration.",
        "Networking": "Study computer networks and protocols.",
        "AWS": "Learn cloud computing using AWS."
    }

    roadmap = []

    for skill in missing_skills:
        roadmap.append({
            "skill": skill,
            "action": learning_resources.get(
                skill,
                f"Study the fundamentals of {skill} and practise projects."
            )
        })

    return roadmap
