"""Poll Pydantic schemas"""
from pydantic import BaseModel, Field, validator
from typing import List, Optional
from datetime import datetime


class PollCreate(BaseModel):
    """Schema for creating a poll"""
    event_id: int
    question: str = Field(..., min_length=5, max_length=255)
    options: List[str] = Field(..., min_items=2, max_items=10)
    
    @validator('options')
    def validate_options(cls, v):
        """Ensure all options are non-empty and unique"""
        if len(v) != len(set(v)):
            raise ValueError('Poll options must be unique')
        if any(not opt.strip() for opt in v):
            raise ValueError('Poll options cannot be empty')
        return v


class PollUpdate(BaseModel):
    """Schema for updating a poll"""
    question: Optional[str] = Field(None, min_length=5, max_length=255)
    options: Optional[List[str]] = Field(None, min_items=2, max_items=10)
    is_active: Optional[bool] = None


class PollVote(BaseModel):
    """Schema for voting on a poll"""
    selected_option: int = Field(..., ge=0)


class PollResponseSchema(BaseModel):
    """Schema for poll response"""
    response_id: int
    poll_id: int
    user_id: int
    selected_option: int
    timestamp: datetime
    
    class Config:
        from_attributes = True


class PollDetailResponse(BaseModel):
    """Schema for detailed poll response"""
    poll_id: int
    event_id: int
    question: str
    options: List[str]
    created_by: int
    is_active: bool
    total_votes: int
    created_at: datetime
    closed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
