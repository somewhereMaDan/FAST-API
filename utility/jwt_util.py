from datetime import datetime, timedelta
import jwt
from jwt import ExpiredSignatureError, InvalidTokenError
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")

def generate_token(payload: dict, expires_in_minutes: int):
    expire = datetime.utcnow() + timedelta(minutes=expires_in_minutes)
    payload.update({"exp": expire})
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verify_jwt(token: str):
    try:
        paylaod = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return paylaod, None
    except ExpiredSignatureError:
        return None, "EXPIRED"
    except InvalidTokenError:
        return None, "Invalid Token"