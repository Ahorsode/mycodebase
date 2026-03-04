"""Chat message model"""
from sqlalchemy import Column, Integer, Text, TIMESTAMP, ForeignKey, Boolean, func
from sqlalchemy.orm import relationship
from config.database import Base


class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    message_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    guest_session_id = Column(Integer, ForeignKey("guest_sessions.session_id", ondelete="SET NULL"), nullable=True)
    message = Column(Text, nullable=False)
    is_pinned = Column(Boolean, default=False)
    pinned_by = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)
    pinned_at = Column(TIMESTAMP, nullable=True)
    is_deleted = Column(Boolean, default=False)
    deleted_by = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)
    deleted_at = Column(TIMESTAMP, nullable=True)
    timestamp = Column(TIMESTAMP, server_default=func.current_timestamp())
    
    event = relationship("Event", back_populates="chat_messages")
    user = relationship("User", back_populates="chat_messages", foreign_keys=[user_id])
    guest_session = relationship("GuestSession", foreign_keys=[guest_session_id])
    pinner = relationship("User", foreign_keys=[pinned_by])
    deleter = relationship("User", foreign_keys=[deleted_by])
