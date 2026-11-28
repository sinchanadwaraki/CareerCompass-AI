import sqlite3
import json


def connect_db():

    connection = sqlite3.connect("careercompass.db")

    return connection


def create_table():

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS career_goals (
            career TEXT PRIMARY KEY,
            target_date TEXT,
            completed_milestones TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_goal(career, target_date, completed_milestones):

    connection = connect_db()

    cursor = connection.cursor()

    milestones_data = json.dumps(completed_milestones)

    cursor.execute("""
        INSERT OR REPLACE INTO career_goals
        (career, target_date, completed_milestones)
        VALUES (?, ?, ?)
    """, (career, target_date, milestones_data))

    connection.commit()
    connection.close()


def load_goal(career):

    connection = connect_db()

    cursor = connection.cursor()

    cursor.execute(
        "SELECT target_date, completed_milestones "
        "FROM career_goals WHERE career = ?",
        (career,)
    )

    result = cursor.fetchone()

    connection.close()

    if result:
        return result[0], json.loads(result[1])

    return None, []