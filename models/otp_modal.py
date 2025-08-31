from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import (
    Column, String, UUID, TIMESTAMP, PrimaryKeyConstraint
)
import uuid

Base = declarative_base()

class Otp(Base):
    __tablename__ = "otp"

    otp = Column(String, nullable=False, index=True)
    verification_id = Column(String, nullable=False) # phone number
    expires_at = Column(TIMESTAMP(timezone=True), nullable=False)
    use_for = Column(String, nullable=False) # PHONE_VERIFICATION or RESET_PASSWORD

    __table_args__ = (
        PrimaryKeyConstraint('otp', 'verification_id'), # need to write this as tuple
    )