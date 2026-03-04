"""Ticket Pydantic schemas"""
from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from models.ticket import TicketType


class TicketCreate(BaseModel):
    """Schema for creating a ticket"""
    event_id: int
    type: TicketType = TicketType.REGULAR
    price: Decimal = Field(..., ge=0, decimal_places=2)
    quantity_available: int = Field(..., ge=1)


class TicketUpdate(BaseModel):
    """Schema for updating a ticket"""
    type: Optional[TicketType] = None
    price: Optional[Decimal] = Field(None, ge=0, decimal_places=2)
    quantity_available: Optional[int] = Field(None, ge=0)


class TicketResponse(BaseModel):
    """Schema for ticket response"""
    ticket_id: int
    event_id: int
    type: TicketType
    price: Decimal
    quantity_available: int
    quantity_sold: int
    
    class Config:
        from_attributes = True
