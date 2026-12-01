from fastapi import FastAPI, HTTPException, Request, Response
from exercises.auth_sessions import create_session, get_user


app = FastAPI()

@app.post("/demo-login")
def demo_login(response: Response):
    session_id = create_session(7, lifetime_seconds=300)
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



