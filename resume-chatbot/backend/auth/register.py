
import re
from database import get_connection
from auth.password import hash_password


def register(email, password):

    # 1. Validate email
    email = email.strip().lower()

    email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(email_pattern, email):
        return "Invalid email address"

    # 2. Validate password
    if len(password) < 8:
        return "Password must contain at least 8 characters"

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # 3. Check whether email already exists
        cursor.execute(
            "SELECT user_id FROM users WHERE email = %s",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            return "Email already registered"

        # 4. Hash password
        hashed_password = hash_password(password)

        # 5. Insert user into database
        cursor.execute(
            """
            INSERT INTO users (email, password_hash)
            VALUES (%s, %s)
            """,
            (email, hashed_password)
        )

        connection.commit()

        return "Registration successful"

    except Exception as e:

        connection.rollback()
        return f"Registration failed: {e}"

    finally:

        cursor.close()
        connection.close()
