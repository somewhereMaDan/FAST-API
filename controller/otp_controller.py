from models.otp_modal import Otp
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import math
import random
from sqlalchemy import text

def create_otp(db: Session, verification_id: str, use_for: str):
    try:
        generated_otp = random.randint(100000, 999999)
        new_otp = Otp(
            otp=str(generated_otp),
            verification_id=verification_id,
            expires_at=datetime.now() + timedelta(minutes=15),
            use_for=use_for
        )
        db.add(new_otp)
        db.commit()
        db.refresh(new_otp)
        return new_otp, None
    except Exception as e:
        db.rollback()
        return None, str(e)


def verify_otp(phone: str, otp: str, use_for: str, db: Session):
    try:
        query = text("""
                SELECT otp, verification_id, use_for, expires_at 
                    from otp 
                    WHERE otp = :otp
                     AND verification_id = :verification_id
                     AND use_for = :use_for
                """)
        result = db.execute(query, {"otp": otp, "verification_id": phone, "use_for": use_for}).fetchone()
        # You don’t get the row itself — you get a Result object, like a cursor. (If you use LIMIT 1 and not fetchone())
        return "OTP Verified", None
    except Exception as e:
        db.rollback()
        return None, str(e)