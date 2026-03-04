"""Event model - SQLAlchemy ORM"""
from sqlalchemy import Column, Integer, String, Text, Date, Time, Boolean, Enum, TIMESTAMP, ForeignKey, JSON, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class ApprovalStatus(str, enum.Enum):
    """Event approval status enumeration"""
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class Event(Base):
    """Event model for event management"""
    __tablename__ = "events"
    
    event_id = Column(Integer, primary_key=True, autoincrement=True)
    organizer_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)
    venue = Column(String(255), nullable=False)
    location = Column(String(100))
    capacity = Column(Integer, default=0)
    is_hybrid = Column(Boolean, default=False)
    image = Column(String(500))  # Event image URL
    approval_status = Column(Enum(ApprovalStatus), default=ApprovalStatus.PENDING)
    cultural_tags = Column(JSON)  # Array of cultural tags
    category_id = Column(Integer, ForeignKey("categories.category_id", ondelete="SET NULL"))
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )
    
    # Relationships
    organizer = relationship("User", back_populates="events", foreign_keys=[organizer_id])
    category = relationship("Category", back_populates="events")
    tickets = relationship("Ticket", back_populates="event", cascade="all, delete-orphan")
    registrations = relationship("Registration", back_populates="event", cascade="all, delete-orphan")
    chat_messages = relationship("ChatMessage", back_populates="event", cascade="all, delete-orphan")
    polls = relationship("Poll", back_populates="event", cascade="all, delete-orphan")
    promotions = relationship("Promotion", back_populates="event", cascade="all, delete-orphan")
    analytics_logs = relationship("AnalyticsLog", back_populates="event", cascade="all, delete-orphan")
    guest_sessions = relationship("GuestSession", back_populates="event", cascade="all, delete-orphan")
    guest_tracking = relationship("GuestEventTracking", back_populates="event", cascade="all, delete-orphan")
    community_access = relationship("EventCommunityAccess", back_populates="event", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Event(id={self.event_id}, title='{self.title}', status='{self.approval_status}')>"
