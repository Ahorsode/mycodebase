"""Event Community Access Pydantic schemas"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.community_access import AccessType


class CommunityAccessCreate(BaseModel):
    """Schema for granting community access"""
    event_id: int
    user_id: Optional[int] = None
    guest_session_id: Optional[int] = None
    access_type: AccessType


class CommunityAccessResponse(BaseModel):
    """Schema for community access response"""
    access_id: int
    event_id: int
    user_id: Optional[int] = None
    guest_session_id: Optional[int] = None
    access_granted_at: datetime
    access_type: AccessType
    last_active: datetime
    
    class Config:
        from_attributes = True
