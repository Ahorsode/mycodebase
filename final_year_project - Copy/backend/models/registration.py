"""Registration model"""
from sqlalchemy import Column, Integer, Enum, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class RegistrationStatus(str, enum.Enum):
    REGISTERED = "registered"
    CHECKED_IN = "checked_in"
    NO_SHOW = "no_show"


class Registration(Base):
    __tablename__ = "registrations"
    
    registration_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    ticket_id = Column(Integer, ForeignKey("tickets.ticket_id", ondelete="SET NULL"))
    status = Column(Enum(RegistrationStatus), default=RegistrationStatus.REGISTERED)
    registration_date = Column(TIMESTAMP, server_default=func.current_timestamp())
    check_in_time = Column(TIMESTAMP, nullable=True)
    
    user = relationship("User", back_populates="registrations")
    event = relationship("Event", back_populates="registrations")
    ticket = relationship("Ticket", back_populates="registrations")
    payment = relationship("Payment", back_populates="registration", uselist=False)
