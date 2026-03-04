"""User model - SQLAlchemy ORM"""
from sqlalchemy import Column, Integer, String, Enum, TIMESTAMP, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class UserRole(str, enum.Enum):
    """User role enumeration"""
    ORGANIZER = "organizer"
    ATTENDEE = "attendee"
    ADMIN = "admin"


class User(Base):
    """User model for authentication and profile management"""
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.ATTENDEE)
    full_name = Column(String(100))
    phone = Column(String(20))
    location = Column(String(100))
    profile_pic_url = Column(String(255))
    points = Column(Integer, default=0)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    updated_at = Column(
        TIMESTAMP,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp()
    )
    
    # Relationships
    events = relationship("Event", back_populates="organizer", foreign_keys="Event.organizer_id")
    registrations = relationship("Registration", back_populates="user")
    chat_messages = relationship("ChatMessage", back_populates="user", foreign_keys="ChatMessage.user_id")
    poll_responses = relationship("PollResponse", back_populates="user")
    user_badges = relationship("UserBadge", back_populates="user")
    preferences = relationship("UserPreference", back_populates="user", uselist=False)
    login_logs = relationship("LoginLog", back_populates="user")
    community_access = relationship("EventCommunityAccess", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.user_id}, username='{self.username}', role='{self.role}')>"
