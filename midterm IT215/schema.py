from pydantic import BaseModel,Field,ConfigDict,EmailStr

class NewStudents(BaseModel):
    full_name:str = Field(...)
    class_name:str = Field(...)
    email:EmailStr = Field(...)
    phone_number:str = Field(...)

class Response(BaseModel):
    id:int
    full_name:str 
    class_name:str 
    email:EmailStr 
    phone_number:str 
    model_config = ConfigDict(from_attributes=True)