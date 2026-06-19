import uuid

from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext

from schemas import UserRegister, UserLogin
from database import get_connection
from sessions import sessions


router = APIRouter()

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


@router.post("/auth/register")
def register(user: UserRegister):

    conn = get_connection()

    cursor = conn.cursor()

    hashed_password = pwd_context.hash(
        user.password
    )

    cursor.execute(
        """
        INSERT INTO users(email, hashed_password)
        VALUES(?,?)
        """,
        (
            user.email,
            hashed_password
        )
    )

    conn.commit()

    conn.close()

    return {
        "message": "User registered successfully"
    }
@router.post("/auth/login")
def login(user: UserLogin):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email = ?
        """,
        (user.email,)
    )

    db_user = cursor.fetchone()

    conn.close()

    if db_user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not pwd_context.verify(
        user.password,
        db_user["hashed_password"]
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