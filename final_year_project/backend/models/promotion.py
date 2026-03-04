"""Promotion model"""
from sqlalchemy import Column, Integer, String, Text, Date, Enum, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class PromoType(str, enum.Enum):
    SOCIAL_MEDIA = "social_media"
    EMAIL = "email"
    BANNER = "banner"


class Promotion(Base):
    __tablename__ = "promotions"
    
    promo_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    promo_type = Column(Enum(PromoType), nullable=False)
    content = Column(Text)
    target_audience = Column(String(255))
    start_date = Column(Date)
    end_date = Column(Date)
    
    event = relationship("Event", back_populates="promotions")
