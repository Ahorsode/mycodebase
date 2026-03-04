"""Payment Pydantic schemas"""
from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from datetime import datetime
from models.payment import PaymentMethod, PaymentStatus


class PaymentCreate(BaseModel):
    """Schema for creating a payment"""
    registration_id: int
    amount: Decimal = Field(..., ge=0, decimal_places=2)
    method: PaymentMethod = PaymentMethod.MOMO
    transaction_id: Optional[str] = Field(None, max_length=100)


class PaymentUpdate(BaseModel):
    """Schema for updating payment status"""
    status: PaymentStatus
    transaction_id: Optional[str] = Field(None, max_length=100)


class PaymentResponse(BaseModel):
    """Schema for payment response"""
    payment_id: int
    registration_id: int
    amount: Decimal
    method: PaymentMethod
    transaction_id: Optional[str] = None
    status: PaymentStatus
    payment_date: datetime
    
    class Config:
        from_attributes = True
