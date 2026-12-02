from pwdlib import PasswordHash

hasher = PasswordHash.recommended()

password = "learning-only-password"

stored_hash = hasher.hash(password)

print(hasher.verify(password, stored_hash))
print(hasher.verify("password", stored_hash))

second_hash = hasher.hash(password)
print(stored_hash == second_hash)