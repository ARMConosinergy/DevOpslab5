from pydantic import BaseModel, EmailStr


class UserInfo(BaseModel):
    id: int
    name: str
    email: EmailStr


class CreateUser(BaseModel):
    name: str
    email: EmailStr
