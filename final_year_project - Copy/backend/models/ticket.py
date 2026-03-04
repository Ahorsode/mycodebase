"""Ticket model"""
from sqlalchemy import Column, Integer, Enum, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class TicketType(str, enum.Enum):
    REGULAR = "Regular"
    VIP = "VIP"
    GROUP = "Group"


class Ticket(Base):
    __tablename__ = "tickets"
    
    ticket_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    type = Column(Enum(TicketType), nullable=False, default=TicketType.REGULAR)
    price = Column(DECIMAL(10, 2), nullable=False)
    quantity_available = Column(Integer, nullable=False)
    quantity_sold = Column(Integer, default=0)
    
    event = relationship("Event", back_populates="tickets")
    registrations = relationship("Registration", back_populates="ticket")
