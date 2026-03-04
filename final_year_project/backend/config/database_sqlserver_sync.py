"""SQL Server database configuration and connection management (synchronous)"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import Generator
import os
from dotenv import load_dotenv

load_dotenv()

# SQL Server Database URL
DATABASE_URL = os.getenv("DATABASE_URL", "mssql+pyodbc://localhost/SQLEXPRESS/prestige_events?driver=ODBC+Driver+17+for+SQL+Server&trusted_connection=yes")

# Create engine for SQL Server
engine = create_engine(
    DATABASE_URL,
    echo=True if os.getenv("DEBUG") == "True" else False,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for models
Base = declarative_base()


# Dependency to get DB session
def get_db() -> Generator:
    """Dependency for getting database sessions"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
