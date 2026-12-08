from datetime import UTC, datetime, timedelta

import jwt
from cryptography.hazmat.primitives.asymmetric import rsa

import json
from jwt.algorithms import RSAAlgorithm

private_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048,
)

public_key = private_key.public_key()

public_jwk = RSAAlgorithm.to_jwk(public_key, as_dict=True)
public_jwk["kid"] = "budget-key-1"

jwks = {"keys": [public_jwk]}

print(json.dumps(jwks, indent=2))