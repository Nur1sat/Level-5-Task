from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime

class StudentBase(BaseModel):
    """Base schema with common student fields"""
    name: str = Field(..., min_length=2, description="Student name, minimum 2 characters")
    age: int = Field(..., ge=16, le=100, description="Student age, between 16 and 100")
    group: str = Field(..., min_length=1, description="Student group/class")
    email: EmailStr = Field(..., description="Student email address, must be unique")
    avatar_url: Optional[str] = Field(None, description="URL to student avatar image")

    @field_validator('avatar_url')
    @classmethod
    def validate_avatar_url(cls, v):
        """Validate avatar URL format if provided"""
        if v is not None and v.strip():
            if not v.startswith(('http://', 'https://')):
                raise ValueError('Avatar URL must start with http:// or https://')
        return v

class StudentCreate(StudentBase):
    """Schema for creating a new student"""
    pass

class StudentUpdate(StudentBase):
    """Schema for updating an existing student"""
    pass

class StudentResponse(StudentBase):
    """Schema for student response with additional fields"""
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class ErrorResponse(BaseModel):
    """Schema for error responses"""
    detail: str