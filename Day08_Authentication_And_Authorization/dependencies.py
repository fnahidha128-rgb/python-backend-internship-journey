from fastapi import Header, HTTPException
from sessions import sessions


def get_current_user(
    authorization: str = Header(...)
):
    parts = authorization.split()

    if len(parts) != 2 or parts[0] != "Bearer":
        raise HTTPException(
            status_code=401,
            detail="Invalid token format"
        )

    token = parts[1]

    if token not in sessions:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return sessions[token]