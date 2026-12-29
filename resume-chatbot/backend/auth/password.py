from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


# Generate password hash
def hash_password(password):

    hashed_password = password_hash.hash(password)

    return hashed_password


# Verify password
def verify_password(password, hashed_password):

    return password_hash.verify(password, hashed_password)