"""Event Community Access model"""
from sqlalchemy import Column, Integer, Enum, TIMESTAMP, ForeignKey, UniqueConstraint, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class AccessType(str, enum.Enum):
    """Access type enumeration"""
    ORGANIZER = "organizer"
    TICKET_HOLDER = "ticket_holder"
    GUEST = "guest"


class EventCommunityAccess(Base):
    """Track who can access event community"""
    __tablename__ = "event_community_access"
    __table_args__ = (
        UniqueConstraint('event_id', 'user_id', name='unique_user_access'),
        UniqueConstraint('event_id', 'guest_session_id', name='unique_guest_access'),
    )
    
    access_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=True)
    guest_session_id = Column(Integer, ForeignKey("guest_sessions.session_id", ondelete="CASCADE"), nullable=True)
    access_granted_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    access_type = Column(Enum(AccessType), nullable=False)
    last_active = Column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )
    
    # Relationships
    event = relationship("Event", back_populates="community_access")
    user = relationship("User", back_populates="community_access")
    guest_session = relationship("GuestSession", back_populates="community_access")
    
    def __repr__(self):
        return f"<EventCommunityAccess(id={self.access_id}, event_id={self.event_id}, type='{self.access_type}')>"
