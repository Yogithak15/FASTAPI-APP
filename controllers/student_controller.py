from fastapi import APIRouter, Request, Depends, Body, status, HTTPException, Header
from database import SessionLocal
from sqlalchemy.orm import Session
from schemas.shcemas import StudentCreate
from models.models import Student

router = APIRouter(prefix='/student', tags=['student'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post('/')
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    nw_std = Student(name=student.name, roll_number=student.roll_number, email=student.email)
    db.add(nw_std)
    db.commit()
    db.refresh(nw_std)
    return nw_std

@router.patch('/')
def patch_student(student: StudentCreate, db: Session = Depends(get_db)):
    if student.id is None:
        return {'error': 'ID is required'}

    data = db.query(Student).filter(Student.id == student.id).first()
    if data is None:
        return {"error": f"Student with id {student.id} not found"}

    if student.name is not None:
        data.name = student.name
    if student.roll_number is not None:
        data.roll_number = student.roll_number
    if student.email is not None:
        data.email = student.email

    db.commit()
    db.refresh(data)
    return data

@router.get('/')
def get_students(request: Request, db: Session = Depends(get_db)):
    query_params = dict(request.query_params)
    query = db.query(Student)

    if query_params:
        for key, value in query_params.items():
            if hasattr(Student, key):
                query = query.filter(getattr(Student, key) == value)

    students = query.all()
    return {"data":students,"status_code":status.HTTP_200_OK}


@router.get('/{id}')
def get_by_id(id: int, db: Session = Depends(get_db)):
    data = db.query(Student).filter(Student.id == id).first()
    return data

@router.delete('/{id}')
def delete_by_id(id:int,db:Session=Depends(get_db)):
    student = db.query(Student).filter(Student.id==id).first()
    if student is None:
        return {"error":f"Student with id {id} not found","status_code":status.HTTP_404_NOT_FOUND}
    else:
        db.delete(student)
        db.commit()
        return {"message":f"Student with id {id} deleted successfully","status_code":status.HTTP_200_OK}
    