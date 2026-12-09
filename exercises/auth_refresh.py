"""Local renewal experiment: complete renew_access_token, then run this module."""

import secrets
import time
from datetime import UTC, datetime, timedelta

import jwt


signing_key = secrets.token_urlsafe(32)
refresh_store = {}


def issue_access_token(user_id: int, lifetime_seconds: int = 300) -> str:
    return jwt.encode(
        {
            "sub": str(user_id),
            "exp": datetime.now(UTC) + timedelta(seconds=lifetime_seconds),
        },
        signing_key,
        algorithm="HS256",
    )

def rotate_refresh_token(refresh_token: str) -> tuple[str, str]:
    user_id = get_refresh_user(refresh_token)
    new_access_toekn = renew_access_token(refresh_token)
    new_refresh = create_refresh_token(user_id)
    del refresh_store[refresh_token]

    if not new_refresh:
        raise ("Issue genrating new refresh token")

    return (new_access_toekn, new_refresh)


def create_refresh_token(user_id: int, lifetime_seconds: int = 3600) -> str:
    token = secrets.token_urlsafe(32)
    refresh_store[token] = {
        "user_id": user_id,
        "expires_at": time.time() + lifetime_seconds,
    }
    return token


def get_refresh_user(refresh_token: str) -> int:
    record = refresh_store.get(refresh_token)
    if record is None:
        raise ValueError("Refresh token is invalid")
    if time.time() >= record["expires_at"]:
        del refresh_store[refresh_token]
        raise ValueError("Refresh token has expired")
    return record["user_id"]


def renew_access_token(refresh_token: str) -> str:
    user_id = get_refresh_user(refresh_token)

    access_token = issue_access_token(user_id)

    if not access_token:
        raise ("generating access token failed")

    return access_token


def main() -> None:
    # Start after a successful login identifying fictional User 7.
    old_access = issue_access_token(7, lifetime_seconds=-1)
    refresh_token = create_refresh_token(7)

    try:
        jwt.decode(old_access, signing_key, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        print("Original access token: expired")

    new_access = renew_access_token(refresh_token)
    claims = jwt.decode(new_access, signing_key, algorithms=["HS256"])
    print("New access token accepted for user:", claims["sub"])

    try:
        jwt.decode(old_access, signing_key, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        print("Original access token: still expired")


if __name__ == "__main__":
    main()
