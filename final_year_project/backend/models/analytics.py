"""Analytics log model"""
from sqlalchemy import Column, Integer, Enum, JSON, TIMESTAMP, ForeignKey, func
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class MetricType(str, enum.Enum):
    ATTENDANCE = "attendance"
    SALES = "sales"
    ENGAGEMENT = "engagement"


class AnalyticsLog(Base):
    __tablename__ = "analytics_logs"
    
    log_id = Column(Integer, primary_key=True, autoincrement=True)
    event_id = Column(Integer, ForeignKey("events.event_id", ondelete="CASCADE"), nullable=False)
    metric_type = Column(Enum(MetricType), nullable=False)
    value = Column(Integer, nullable=False)
    log_date = Column(TIMESTAMP, server_default=func.current_timestamp())
    details = Column(JSON)
    
    event = relationship("Event", back_populates="analytics_logs")
