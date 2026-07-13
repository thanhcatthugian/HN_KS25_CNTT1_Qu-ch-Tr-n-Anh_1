from model import *
from schema import *
from sqlalchemy.orm import Session

def show_all(db:Session):
    return db.query(Students).all()


def search_through_class(student_class:str,db:Session):
    search_information = db.query(Students).filter(Students.class_name.like(f"%{student_class}%")).all()
    if search_information:
        return search_information
    return None

def show_through_id(student_id:int,db:Session):
    information_through_id = db.query(Students).filter(Students.id==student_id).first()
    if information_through_id:
        return information_through_id
    return None

def add_student(new_student:NewStudents,db:Session):
    totally_new = Students(
        full_name = new_student.full_name,
        class_name = new_student.class_name,
        email = new_student.email,
        phone_number = new_student.phone_number
    )
    db.add(totally_new)
    db.commit()
    db.refresh(totally_new)
    return totally_new

def update_student_through_id(student_id:int,update_student:NewStudents,db:Session):
    student_information = db.query(Students).filter(Students.id==student_id).first()
    if student_information:
        student_information.class_name=update_student.class_name
        student_information.email = update_student.email
        student_information.full_name = update_student.full_name
        student_information.phone_number = update_student.phone_number
        db.commit()
        db.refresh(student_information)
        return student_information
    return None

def remove_student(student_id:int,db:Session):
    student_information = db.query(Students).filter(Students.id==student_id).first()
    if student_information:
        db.delete(student_information)
        db.commit()
        return student_information
    return None