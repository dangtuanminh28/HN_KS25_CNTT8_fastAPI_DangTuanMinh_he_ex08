from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    full_name: str = Field(min_length=1)
    email: str = Field(min_length=1)
    password: str = Field(min_length=6)
    phone_number: str = Field(min_length=9)

class StudentResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone_number: str
    class Config:
        from_attributes = True