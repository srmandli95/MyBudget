from datetime import UTC, datetime, timedelta

import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)

public_key = private_key.public_key()

payload = {
    "sub": "7",
    "exp": datetime.now(UTC) + timedelta(minutes=5),
}

token = jwt.encode(payload, private_key, algorithm="RS256")

verified_claims = jwt.decode(token, public_key, algorithms=["RS256"])

print(verified_claims["sub"])