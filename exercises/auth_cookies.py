from fastapi import FastAPI, HTTPException, Request, Response
from exercises.auth_sessions import create_session, get_user, logout
from pydantic import BaseModel
from pwdlib import PasswordHash

hasher = PasswordHash.recommended()

users = {
    "srikar": {
        "id": 7,
        "password": hasher.hash("learning-only-password"),
    }
}

class LoginInput(BaseModel):
    username: str
    password: str


app = FastAPI()

@app.post("/login")
def login(credentials: LoginInput, response: Response):
    user = users.get(credentials.username)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username")

    password_hash_val = user["password"]

    if not hasher.verify(credentials.password, password_hash_val):
        raise HTTPException(status_code=401, detail="Invalid password")


    session_id = create_session(user["id"], lifetime_seconds=300)
    response.set_cookie(
        key="session_id",
        value=session_id,
        httponly=True,
        samesite="lax",
        path="/",
    )
    
    return {"message": "Demo session created"}

@app.get("/me")
def current_user(request: Request):
    session_id = request.cookies.get("session_id")

    if session_id is None:
        raise HTTPException(status_code=401, detail="Login required")

    user_id = get_user(session_id)

    if user_id is None:
        raise HTTPException(status_code=401, detail="Session invalid or expired")

    return {"user_id": user_id}

@app.get("/bearer-me")
def bearer_user(request: Request):
    authorization = request.headers.get("Authorization")
    if not authorization:
        raise HTTPException(status_code=401, detail="missing header")
        
    scheme, separator, token = authorization.partition(" ")

    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=401, detail="Expected Bearer token")
    user_id = get_user(token)

    if not user_id:
        raise HTTPException(status_code=401, detail="unknown token")

    return {"user_id": user_id}


@app.post("/logout")
def end_session(request: Request, response: Response):
    session_id = request.cookies.get("session_id")

    user_id = get_user(session_id)

    if not user_id:
        raise HTTPException(status_code=401, detail="Invalid Session")

    response.delete_cookie(key="session_id", path="/")
    _ = logout(session_id)



