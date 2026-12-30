
from database import get_connection


def save_chat(user_id, question, answer):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO chat_history (user_id, question, answer)
            VALUES (%s, %s, %s)
            """,
            (user_id, question, answer)
        )

        connection.commit()

        return "Chat saved successfully"

    finally:
        connection.close()


def get_chat_history(user_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT question, answer, created_at
            FROM chat_history
            WHERE user_id = %s
            ORDER BY created_at ASC
            """,
            (user_id,)
        )

        history = cursor.fetchall()

        return history

    finally:
        connection.close()
