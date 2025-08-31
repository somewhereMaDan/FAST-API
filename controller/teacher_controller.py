from fastapi import status, HTTPException
from controller.otp_controller import create_otp, verify_otp
from sqlalchemy.orm import Session
from db import get_db
from fastapi import Depends
from utility.jwt_util import generate_token, verify_jwt
from utility.hash_util import create_hash
from sqlalchemy import text
from models.teacher_modal import Teacher

teachers_arr = ["Madan", "Kittu"]


def get_all_teachers():
    return {"teachers": teachers_arr}


def t_start_number_verification(phone: str, use_for: str, db: Session = Depends(get_db)):
    if not phone:
        raise HTTPException(status_code=404, detail="Phone no. is required")

    otp, err = create_otp(db, verification_id=phone, use_for=use_for)

    if err:
        raise HTTPException(status_code=500, detail="Internal Server Error")
    return {
        "message": f"Phone no. from body: {phone}",
        "otp": otp.otp,
        "expires_at": otp.expires_at
    }


def t_verify_number(phone: str, otp: str, db: Session = Depends(get_db)):
    if not phone or not otp:
        raise HTTPException(
            status_code=404, detail="Phone no. and otp is required")

    check_verify, err = verify_otp(phone, otp, "PHONE_VERIFICATION", db)

    if err:
        raise HTTPException(status_code=500, detail=err)

    access_hash = generate_token({"phone": "7547810375"}, 60)

    return {
        "message": {check_verify},
        "token": access_hash,
        "KEY_TO_GET": "email"
    }


def teacher_create_db_execution(data, hashed_password, db: Session):
    try:
        new_teacher = Teacher(
            name= data.name,
            p_contact= data.p_contact,
            email= data.email,
            password= hashed_password
        )
        db.add(new_teacher)
        db.commit()
        db.refresh(new_teacher)

        return new_teacher, None
    
    except Exception as error_msg:
        db.rollback()
        error_msg = str (error_msg).lower()

        if 'unique' in error_msg:
            return None, 'DUPLICATE'
        return None, str(error_msg)

def teacher_create(data, db: Session = Depends(get_db)):
    try:
        if not data.access_hash:
            raise HTTPException(
                status_code=404, detail="access_hash is required")

        if not data.email or not data.p_contact or not data.password or not data.name:
            raise HTTPException(
                status_code=404, detail="All fields are required")

        payload, verify_err = verify_jwt(data.access_hash)

        if verify_err:
            raise HTTPException(status_code=500, detail=verify_err)

        hashed_password, pass_hash_err = create_hash(data.password)

        if pass_hash_err:
            raise HTTPException(
                status_code=500, detail="Internal Server error")

        new_teacher, db_error = teacher_create_db_execution(
            data, hashed_password, db)

        if db_error:
            if db_error == "DUPLICATE":
                raise HTTPException(
                    status_code=400, detail="Teacher already exits with this email or phone")
            raise HTTPException(status_code=500, detail=db_error)

        jwt_token = generate_token({"teacher_id": str(new_teacher.id), "modified_at": new_teacher.password_last_modified}, 60)
        return {
            "message": "Teacher Created Successfully",
            "jwt_token": jwt_token,
            "teacher": new_teacher
        }
    except Exception as e:
        db.rollback()
        return str(e)
