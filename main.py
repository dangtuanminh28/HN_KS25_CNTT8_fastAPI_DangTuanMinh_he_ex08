from fastapi import FastAPI, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from typing import List
from database import get_db
from models import StudentModel
from schemas import StudentCreate, StudentResponse
app = FastAPI()

@app.post("/students", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(student_in: StudentCreate, db: Session = Depends(get_db)):
    try:
        check_email = db.query(StudentModel).filter(StudentModel.email == student_in.email.strip()).first()
        if check_email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email này đã được sử dụng!"
            )

        check_phone = db.query(StudentModel).filter(StudentModel.phone_number == student_in.phone_number.strip()).first()
        if check_phone:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Số điện thoại đã tồn tại!"
            )

        new_student = StudentModel(
            full_name=student_in.full_name.strip(),
            email=student_in.email.strip(),
            password=student_in.password.strip(),
            phone_number=student_in.phone_number.strip()
        )

        db.add(new_student)
        db.commit()
        db.refresh(new_student)
        return new_student

    except HTTPException:
        db.rollback()
        raise
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Lỗi dữ liệu!"
        )


@app.get("/students", response_model=List[StudentResponse], status_code=status.HTTP_200_OK)
def get_all_students(db: Session = Depends(get_db)):
    students = db.query(StudentModel).all()
    return students

@app.get("/students/{id}", response_model=StudentResponse, status_code=status.HTTP_200_OK)
def get_student_by_id(id: int, db: Session = Depends(get_db)):
    student = db.query(StudentModel).filter(StudentModel.id == id).first()
    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="ID không tồn tại!"
        )

    return student