"""Badge models for gamification"""
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from config.database import Base


class Badge(Base):
    __tablename__ = "badges"
    
    badge_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    criteria = Column(String(255))
    
    user_badges = relationship("UserBadge", back_populates="badge")


class UserBadge(Base):
    __tablename__ = "user_badges"
    
    user_badge_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    badge_id = Column(Integer, ForeignKey("badges.badge_id", ondelete="CASCADE"), nullable=False)
    earned_at = Column(TIMESTAMP, server_default=func.current_timestamp())
    
    user = relationship("User", back_populates="user_badges")
    badge = relationship("Badge", back_populates="user_badges")
