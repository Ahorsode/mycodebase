"""Chat message Pydantic schemas"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatMessageCreate(BaseModel):
    """Schema for creating a chat message"""
    event_id: int
    message: str = Field(..., min_length=1, max_length=5000)


class ChatMessageUpdate(BaseModel):
    """Schema for updating a chat message"""
    message: str = Field(..., min_length=1, max_length=5000)


class ChatMessagePin(BaseModel):
    """Schema for pinning/unpinning a message"""
    is_pinned: bool


class ChatMessageResponse(BaseModel):
    """Schema for chat message response"""
    message_id: int
    event_id: int
    user_id: int
    guest_session_id: Optional[int] = None
    message: str
    is_pinned: bool
    pinned_by: Optional[int] = None
    pinned_at: Optional[datetime] = None
    is_deleted: bool
    deleted_by: Optional[int] = None
    deleted_at: Optional[datetime] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True
