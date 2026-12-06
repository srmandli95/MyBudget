import base64
import json
import secrets

import jwt
import pytest


def test_rejects_changed_payload():
    secret_key = secrets.token_urlsafe(32)
    token = jwt.encode({"sub": "7"}, secret_key, algorithm="HS256")

    # Confirm the original token is valid.
    claims = jwt.decode(token, secret_key, algorithms=["HS256"])
    assert claims["sub"] == "7"

    header, original_payload, signature = token.split(".")

    # TODO: Change claims["sub"] to "99".
    claims["sub"] = "99"

    # Encode the changed JSON into the token's text format.
    changed_payload = (
        base64.urlsafe_b64encode(json.dumps(claims).encode())
        .rstrip(b"=")
        .decode()
    )

    # Keep the original signature.
    tampered_token = f"{header}.{changed_payload}.{signature}"

    with pytest.raises(jwt.InvalidSignatureError):
        jwt.decode(
            tampered_token,
            secret_key,
            algorithms=["HS256"],
        )