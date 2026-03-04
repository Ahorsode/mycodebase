"""User preference model"""
from sqlalchemy import Column, Integer, JSON, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from config.database import Base


class UserPreference(Base):
    __tablename__ = "user_preferences"
    
    preference_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    preferred_categories = Column(JSON)
    preferred_languages = Column(JSON)
    preferred_locations = Column(JSON)
    updated_at = Column(TIMESTAMP, server_default=func.current_timestamp(), onupdate=func.current_timestamp())
    
    user = relationship("User", back_populates="preferences")
