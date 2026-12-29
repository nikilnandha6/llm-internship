from database import get_connection
from auth.password import verify_password
from auth.jwt_handler import create_access_token

def login(email, password):

    email = email.strip().lower()

    connection = get_connection()

    try:

        cursor = connection.cursor()

        # 1. Find user using email
        cursor.execute(
            """
            SELECT user_id, password_hash, status
            FROM users
            WHERE email = %s
            """,
            (email,)
        )

        user = cursor.fetchone()

        # 2. Check whether user exists
        if not user:
            return {
                "success": False,
                "message": "Invalid email or password"
            }

        user_id, stored_hash, status = user

        # 3. Verify password
        if not verify_password(password, stored_hash):
            return {
                "success": False,
                "message": "Invalid email or password"
            }

        # 4. Check account status
        if status != 1:
            return {
                "success": False,
                "message": "Your account is inactive"
            }

        # 5. Generate JWT
        token = create_access_token(user_id)

        return {
            "success": True,
            "message": "Login successful",
            "user_id": user_id,
            "access_token": token,
            "token_type": "bearer"
        }

    finally:
        connection.close()
