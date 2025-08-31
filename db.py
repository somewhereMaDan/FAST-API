from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine, text
import os
from fastapi import FastAPI
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

DB_HOST = os.getenv("DB_HOST")

BASE_DIR = os.path.dirname(__file__)
CA_PATH = os.path.join(BASE_DIR, "ca.pem")

engine = create_engine(
    DB_HOST,
    connect_args={
        "sslmode": "verify-full",
        "sslrootcert": CA_PATH,
    }
)

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_db_connection():
    try:
        db = SessionLocal()
        db.execute(text("SELECT 1"))
        db.close()
        print("✅ Database connected successfully!")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False