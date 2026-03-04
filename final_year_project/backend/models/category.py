"""Category model"""
from sqlalchemy import Column, Integer, String, Text, Enum
from sqlalchemy.orm import relationship
from config.database import Base
import enum


class Language(str, enum.Enum):
    ENGLISH = "English"
    TWI = "Twi"
    GA = "Ga"
    EWE = "Ewe"
    OTHER = "Other"


class Category(Base):
    __tablename__ = "categories"
    
    category_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)
    description = Column(Text)
    language = Column(Enum(Language), default=Language.ENGLISH)
    
    events = relationship("Event", back_populates="category")
