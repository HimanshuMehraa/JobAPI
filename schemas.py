from pydantic import BaseModel, EmailStr
from typing import List, Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str  # "candidate" or "recruiter"

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class JobCreate(BaseModel):
    title: str
    description: str

class JobOut(BaseModel):
    id: int
    title: str
    description: str
    recruiter_id: int

    class Config:
        from_attributes = True

class ApplyJob(BaseModel):
    job_id: int

class ApplicationOut(BaseModel):
    id: int
    job: JobOut

    class Config:
        from_attributes = True
