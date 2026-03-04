"""Event Pydantic schemas for request/response validation"""
from pydantic import BaseModel, Field, validator
from typing import Optional, List
from datetime import date, time, datetime
from models.event import ApprovalStatus


class EventBase(BaseModel):
    """Base event schema"""
    title: str = Field(..., min_length=5, max_length=255)
    description: str = Field(..., min_length=20)
    date: date
    time: time
    venue: str = Field(..., max_length=255)
    location: Optional[str] = Field(None, max_length=100)
    capacity: int = Field(default=0, ge=0)
    is_hybrid: bool = False
    image: Optional[str] = Field(None, max_length=500)
    cultural_tags: Optional[List[str]] = []
    category_id: Optional[int] = None


class EventCreate(EventBase):
    """Schema for creating an event"""
    pass


class EventUpdate(BaseModel):
    """Schema for updating an event"""
    title: Optional[str] = Field(None, min_length=5, max_length=255)
    description: Optional[str] = Field(None, min_length=20)
    date: Optional[date] = None
    time: Optional[time] = None
    venue: Optional[str] = Field(None, max_length=255)
    location: Optional[str] = Field(None, max_length=100)
    capacity: Optional[int] = Field(None, ge=0)
    is_hybrid: Optional[bool] = None
    image: Optional[str] = Field(None, max_length=500)
    cultural_tags: Optional[List[str]] = None
    category_id: Optional[int] = None


class EventResponse(EventBase):
    """Schema for event response"""
    event_id: int
    organizer_id: int
    approval_status: ApprovalStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class EventApproval(BaseModel):
    """Schema for admin event approval"""
    approval_status: ApprovalStatus


class EventListResponse(BaseModel):
    """Schema for paginated event list"""
    total: int
    page: int
    page_size: int
    events: List[EventResponse]
