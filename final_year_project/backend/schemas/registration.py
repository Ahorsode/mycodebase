"""Registration Pydantic schemas"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.registration import RegistrationStatus


class RegistrationCreate(BaseModel):
    """Schema for creating a registration"""
    event_id: int
    ticket_id: Optional[int] = None


class RegistrationUpdate(BaseModel):
    """Schema for updating a registration"""
    status: RegistrationStatus


class CheckInRequest(BaseModel):
    """Schema for checking in an attendee"""
    registration_id: int


class RegistrationResponse(BaseModel):
    """Schema for registration response"""
    registration_id: int
    user_id: int
    event_id: int
    ticket_id: Optional[int] = None
    status: RegistrationStatus
    registration_date: datetime
    check_in_time: Optional[datetime] = None
    
    class Config:
        from_attributes = True
