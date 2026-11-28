
from career_data import careers


def recommend_careers(student_skills, student_interests):

    recommendations = []

    for career, details in careers.items():

        required_skills = details["skills"]
        required_interests = details["interests"]

        matched_skills = set(student_skills) & set(required_skills)
        matched_interests = set(student_interests) & set(required_interests)

        skill_score = len(matched_skills) / len(required_skills) * 100
        interest_score = len(matched_interests) / len(required_interests) * 100

        final_score = (skill_score * 0.6) + (interest_score * 0.4)

        recommendations.append({
            "career": career,
            "score": round(final_score, 2),
            "description": details["description"],
            "matched_skills": list(matched_skills),
            "missing_skills": list(set(required_skills) - matched_skills)
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations
