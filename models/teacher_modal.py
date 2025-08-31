from sqlalchemy import (
    Column, String, Text, Enum,
    DECIMAL, TIMESTAMP, Boolean, Index
)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from geoalchemy2 import Geography


Base = declarative_base()


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    p_contact = Column(String, nullable=False, unique=True)
    s_contact = Column(String, nullable=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)

    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())

    state = Column(String, nullable=True)
    area = Column(String, nullable=True)
    pincode = Column(String, nullable=True)

    location = Column(Geography(geometry_type="POINT", srid=4326), nullable=True)
    latitude = Column(String, nullable=True)
    longitude = Column(String, nullable=True)

    subscription_validity = Column(TIMESTAMP(timezone=True), nullable=True)
    password_last_modified = Column(TIMESTAMP(timezone=True), nullable=True)

    profile_pic = Column(String, nullable=True)
    introduction = Column(Text, nullable=True)
    teaching_desc = Column(Text, nullable=True)
    video_url = Column(String, nullable=True)
    lesson_price = Column(DECIMAL, default=0)   

    current_status = Column(String, nullable=True)
    teaching_mode = Column(
        Enum("ONLINE", "OFFLINE", "BOTH", name="teaching_mode_enum"),
        default="BOTH"
    )
    referral = Column(String, nullable=True)

    basic_done = Column(Boolean, default=False)
    location_done = Column(Boolean, default=False)
    later_onboarding_done = Column(Boolean, default=False)

    __table_args__ = (
        # Create GIST index on location
        Index('teachers_location_index', 'location', postgresql_using='gist'),
    )