import uuid

from fastapi import FastAPI, HTTPException
from passlib.context import CryptContext

from schemas import UserRegister, UserLogin
from sessions import sessions

app = FastAPI()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

users = {}


@app.post("/auth/register")
def register(user: UserRegister):

    if user.email in users:
        raise HTTPException(
            status_code=400,
            detail="User already exists"
        )

    users[user.email] = pwd_context.hash(user.password)

    return {
        "message": "User registered successfully"
    }


@app.post("/auth/login")
def login(user: UserLogin):

    if user.email not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not pwd_context.verify(
        user.password,
        users[user.email]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = str(uuid.uuid4())

    sessions[token] = user.email

    return {
        "token": token
    }