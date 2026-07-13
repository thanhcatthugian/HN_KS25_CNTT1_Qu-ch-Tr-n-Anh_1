from fastapi import FastAPI,HTTPException,status,Depends,Path,Query,Request
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from datetime import datetime
from database import *
from model import *
from schema import *
from user_service import *

app = FastAPI()

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

Base.metadata.create_all(bind = engine)

def create_response(
        status_code:int,
        message:str,
        error = None,
        data = None,
        path = ""
):
    return JSONResponse(
        status_code= status_code,
        content={
            "status_code":status_code,
            "message":message,
            "error":error,
            "data":data,
            "timestamp":datetime.now().isoformat(),
            "path":path
        }
    )

@app.exception_handler(RequestValidationError)

def request_validation_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=422,
        message= "Lỗi định dạng dữ liệu",
        error=exc.errors(),
        path = request.url.path
    )

@app.exception_handler(HTTPException)

def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path = request.url.path
    )

@app.exception_handler(Exception)

def exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL SERVER ERROR] Path: {request.url.path} | {str(exc)}")
    return create_response(
        status_code=500,
        message="Server gặp sự cố, vui lòng thử lại sau",
        path=request.url.path
    )


@app.get("/")
def check_server():
    return "API đang chạy"

@app.get("/students",response_model=list[Response],status_code=status.HTTP_200_OK)
def show_all_students(request:Request,db:Session = Depends(get_db)):
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lấy dữ liệu thành công",
        data=jsonable_encoder(show_all(db)),
        path = request.url.path
    )

@app.get("/students/search",response_model=list[Response],status_code=status.HTTP_200_OK)

def search_student(request:Request,student_class:str = Query(...) ,db:Session = Depends(get_db)):
    search_information = search_through_class(student_class,db)
    if search_information is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy thông tin sinh viên"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lấy dữ liệu thành công",
        data=jsonable_encoder(search_information),
        path = request.url.path
    )

@app.get("/students/{student_id}",response_model=Response,status_code=status.HTTP_200_OK)

def show_student_through_id(request:Request,student_id:int = Path(...),db:Session = Depends(get_db)):
    student_information = show_through_id(student_id,db)
    if student_information is None:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy thông tin sinh viên"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Lấy dữ liệu thành công",
        data=jsonable_encoder(student_information),
        path = request.url.path
    )

@app.post("/students",response_model=Response,status_code=status.HTTP_201_CREATED)
def add_new_student(request:Request,new_student:NewStudents,db:Session = Depends(get_db)):
    new_information = add_student(new_student,db)
    return create_response(
        status_code=status.HTTP_201_CREATED,
        message="Thêm dữ liệu thành công",
        data=jsonable_encoder(new_information),
        path = request.url.path
    )

@app.put("/students/{student_id}",response_model=Response,status_code=status.HTTP_200_OK)
def update_student_information(request:Request,update_student:NewStudents,student_id:int = Path(...),db:Session = Depends(get_db)):
    new_information = update_student_through_id(student_id,update_student,db)
    if new_information is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy thông tin sinh viên"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Cập nhật dữ liệu thành công",
        data=jsonable_encoder(new_information),
        path = request.url.path
    )

@app.delete("/students/{student_id}",response_model=Response,status_code=status.HTTP_200_OK)
def remove_student_information(request:Request,student_id:int = Path(...),db:Session = Depends(get_db)):
    student_information = remove_student(student_id,db)
    if student_information is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy thông tin sinh viên"
        )
    return create_response(
        status_code=status.HTTP_200_OK,
        message="Xóa dữ liệu thành công",
        path = request.url.path
    )


