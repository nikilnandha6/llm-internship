from fastapi import HTTPException, Request
from auth.jwt_handler import verify_access_token
from database import get_connection

def get_current_user(request: Request):

    # Get JWT from the HttpOnly cookie
    token = request.cookies.get("access_token")

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )

    # Verify JWT
    user_id = verify_access_token(token)

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    # Check account status
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT status
            FROM users
            WHERE user_id = %s
            """,
            (user_id,)
        )

        user = cursor.fetchone()

        if user is None or user[0] != 1:
            raise HTTPException(
                status_code=403,
                detail="User account is inactive or unavailable"
            )

        return user_id

    finally:
        connection.close()