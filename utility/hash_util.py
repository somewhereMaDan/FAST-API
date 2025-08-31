from argon2 import PasswordHasher, exceptions

ph = PasswordHasher()


def create_hash(password: str):
    try:
        if not password or not isinstance(password, str):
            return None, "Password must a non empty string"
        hashed_password = ph.hash(password)
        return hashed_password, None
    except exceptions.HashingError as e:
        return None, str(e)
