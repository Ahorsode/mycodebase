"""Payment model"""
from sqlalchemy import Column, Integer, String, Enum, DECIMAL, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class PaymentMethod(str, enum.Enum):
    MOMO = "MoMo"
    CARD = "Card"
    CASH = "Cash"


class PaymentStatus(str, enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"
    REFUNDED = "refunded"


class Payment(Base):
    __tablename__ = "payments"
    
    payment_id = Column(Integer, primary_key=True, autoincrement=True)
    registration_id = Column(Integer, ForeignKey("registrations.registration_id", ondelete="CASCADE"), nullable=False)
    amount = Column(DECIMAL(10, 2), nullable=False)
    method = Column(Enum(PaymentMethod), default=PaymentMethod.MOMO)
    transaction_id = Column(String(100), unique=True)
    status = Column(Enum(PaymentStatus), default=PaymentStatus.PENDING)
    payment_date = Column(TIMESTAMP, server_default=func.current_timestamp())
    
    registration = relationship("Registration", back_populates="payment")
