"""Guest Session Models"""
from sqlalchemy import Column, Integer, String, Enum, DateTime, Boolean, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum

from config.database import Base


class GuestType(str, enum.Enum):
    PUBLIC = "public"
    ORGANIZER = "organizer"


class GuestSession(Base):
    """Guest sessions for trial users"""
    __tablename__ = "guest_sessions"

    session_id = Column(Integer, primary_key=True, index=True)
    session_token = Column(String(255), unique=True, nullable=False, index=True)
    guest_type = Column(Enum(GuestType), nullable=False, default=GuestType.PUBLIC)
    guest_email = Column(String(100), nullable=True)
    guest_name = Column(String(100), nullable=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=True)
    event_duration_hours = Column(Integer, nullable=True)
    session_start = Column(DateTime, default=datetime.utcnow)
    session_end = Column(DateTime, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    event = relationship("Event", back_populates="guest_sessions")
    login_logs = relationship("LoginLog", back_populates="guest_session", cascade="all, delete-orphan")
    event_tracking = relationship("GuestEventTracking", back_populates="guest_session", cascade="all, delete-orphan")
    community_access = relationship("EventCommunityAccess", back_populates="guest_session", cascade="all, delete-orphan")
    chat_messages = relationship("ChatMessage", back_populates="guest_session")


class LoginType(str, enum.Enum):
    USER = "user"
    GUEST = "guest"
    ADMIN = "admin"


class LoginStatus(str, enum.Enum):
    SUCCESS = "success"
    FAILED = "failed"
    LOCKED = "locked"


class LoginLog(Base):
    """Login attempt logs"""
    __tablename__ = "login_logs"

    log_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)
    guest_session_id = Column(Integer, ForeignKey("guest_sessions.session_id", ondelete="SET NULL"), nullable=True)
    email = Column(String(100), nullable=True)
    login_type = Column(Enum(LoginType), nullable=False)
    status = Column(Enum(LoginStatus), nullable=False)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(Text, nullable=True)
    failure_reason = Column(String(255), nullable=True)
    login_timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    logout_timestamp = Column(DateTime, nullable=True)
    session_duration = Column(Integer, nullable=True)  # in minutes

    # Relationships
    user = relationship("User", back_populates="login_logs")
    guest_session = relationship("GuestSession", back_populates="login_logs")


class EventStatus(str, enum.Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ConversionStatus(str, enum.Enum):
    PENDING = "pending"
    CONVERTED = "converted"
    EXPIRED = "expired"


class GuestEventTracking(Base):
    """Track events created by guest organizers"""
    __tablename__ = "guest_event_tracking"

    tracking_id = Column(Integer, primary_key=True, index=True)
    guest_session_id = Column(Integer, ForeignKey("guest_sessions.session_id", ondelete="CASCADE"), nullable=False)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    event_created_at = Column(DateTime, default=datetime.utcnow)
    event_status = Column(Enum(EventStatus), default=EventStatus.ACTIVE)
    conversion_status = Column(Enum(ConversionStatus), default=ConversionStatus.PENDING)
    converted_user_id = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)

    # Relationships
    guest_session = relationship("GuestSession", back_populates="event_tracking")
    event = relationship("Event", back_populates="guest_tracking")
    converted_user = relationship("User", foreign_keys=[converted_user_id])
