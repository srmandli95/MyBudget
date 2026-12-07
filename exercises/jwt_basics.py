import secrets
from datetime import UTC, datetime, timedelta
import jwt

secret_key = secrets.token_urlsafe(32)
print(secret_key)
payload = {
    "sub" : "7",
    "exp": datetime.now(UTC) + timedelta(minutes=1),
    "iss": "mybudget-auth",
    "aud": "mybudget-api,
}

token = jwt.encode(payload, secret_key, algorithm="HS256")

verified_claims = jwt.decode(
    token,
    secret_key,
    algorithms=["HS256"],
    issuer="mybudget-auth",
    audience="other-api",
    options={"require": ["exp", "iss", "aud"]},
)

print(token)
print(len(token.split(".")))
print(verified_claims["sub"])