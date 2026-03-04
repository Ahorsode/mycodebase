"""Poll models"""
from sqlalchemy import Column, Integer, String, JSON, TIMESTAMP, Boolean, ForeignKey, func, UniqueConstraint
from sqlalchemy.orm import relationship
from config.database import Base


class Poll(Base):
    __tablename__ = "polls"
    
    poll_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    question = Column(String(255), nullable=False)
    options = Column(JSON, nullable=False)
    created_by = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    is_active = Column(Boolean, default=True)
    total_votes = Column(Integer, default=0)
    created_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    closed_at = Column(TIMESTAMP, nullable=True)
    
    event = relationship("Event", back_populates="polls")
    creator = relationship("User", foreign_keys=[created_by])
    responses = relationship("PollResponse", back_populates="poll", cascade="all, delete-orphan")


class PollResponse(Base):
    __tablename__ = "poll_responses"
    __table_args__ = (UniqueConstraint('poll_id', 'user_id', name='unique_vote'),)
    
    response_id = Column(Integer, primary_key=True, autoincrement=True)
    poll_id = Column(Integer, ForeignKey("polls.poll_id", ondelete="CASCADE"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    selected_option = Column(Integer, nullable=False)
    timestamp = Column(TIMESTAMP, server_default=func.current_timestamp())
    
    poll = relationship("Poll", back_populates="responses")
    user = relationship("User", back_populates="poll_responses")
