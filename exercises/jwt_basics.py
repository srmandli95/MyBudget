import secrets
from datetime import UTC, datetime, timedelta
import jwt

secret_key = secrets.token_urlsafe(32)
print(secret_key)
payload = {
    "sub" : "7",
    "exp": datetime.now(UTC) - timedelta(minutes=1),
}

token = jwt.encode(payload, secret_key, algorithm="HS256")

verified_claims = jwt.decode(token, secret_key, algorithms=["HS256"])

print(token)
print(len(token.split(".")))
print(verified_claims["sub"])