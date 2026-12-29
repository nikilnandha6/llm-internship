from fastapi import FastAPI, HTTPException, Depends, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from auth.register import register
from auth.login import login
from auth.dependencies import get_current_user

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Request format for registration and login
class UserRequest(BaseModel):
    email: str
    password: str


# Home endpoint
@app.get("/")
def home():
    return {"message": "Resume Chatbot API is running"}


# Registration endpoint
@app.post("/register")
def register_user(user: UserRequest):

    result = register(user.email, user.password)

    if result != "Registration successful":
        raise HTTPException(
            status_code=400,
            detail=result
        )

    return {"message": result}


# Login endpoint
@app.post("/login")
def login_user(user: UserRequest, response: Response):

    result = login(user.email, user.password)

    if not result["success"]:
        raise HTTPException(
            status_code=401,
            detail=result["message"]
        )

    # Get JWT token
    token = result["access_token"]

    # Store JWT in an HttpOnly cookie
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=1800,
        path="/"
    )

    return {
        "success": True,
        "message": "Login successful",
        "user_id": result["user_id"]
    }

@app.post("/logout")
def logout_user(response: Response):

    response.delete_cookie(
        key="access_token",
        httponly=True,
        secure=False,
        samesite="lax",
        path="/"
    )

    return {
        "message": "Logout successful"
    }


# Protected endpoint
@app.get("/me")
def get_user(user_id: int = Depends(get_current_user)):

    return {
        "message": "You are authenticated!",
        "user_id": user_id
    }