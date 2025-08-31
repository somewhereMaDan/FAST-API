from fastapi import APIRouter
from controller import teacher_controller
from pydantic import BaseModel
from db import get_db
from sqlalchemy.orm import Session
from fastapi import Depends

router = APIRouter()


class Teacher_start(BaseModel):
    phone: str

class t_verify_otp(BaseModel):
    phone: str
    otp: str

class t_create(BaseModel):
    name: str
    p_contact: str
    email: str
    password : str
    access_hash : str

@router.get('/get_Teachers')
def getTeacher():
    return teacher_controller.get_all_teachers()


@router.post('/teacher/start_no_ver')
def t_start_no_ver(data: Teacher_start, db: Session = Depends(get_db)):
    return teacher_controller.t_start_number_verification(
        phone=data.phone,
        use_for="PHONE_VERIFICATION",
        db=db
    )

@router.post('/teacher/verifyOtp')
def t_verify_otp(data: t_verify_otp, db: Session = Depends(get_db)):
    return teacher_controller.t_verify_number(
        phone=data.phone,
        otp=data.otp,
        db=db
    )

@router.post('/teacher/create')
def t_create(data: t_create, db: Session = Depends(get_db)):
    return teacher_controller.teacher_create(data, db=db)