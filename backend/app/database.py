#Load environment variables
import os
from pathlib import Path
from dotenv import load_dotenv

#SQLAlchemy imports
from sqlalchemy import create_engine 
from sqlalchemy.orm import declarative_base, sessionmaker 

#Locate project root and load .env
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

#Retrive PostgreSQL connection string
DATABASE_URL = os.getenv("DATABASE_URL")

#Check that the connection string exists
if not DATABASE_URL:
    raise ValueError("DATABASE_URL is missing the .env file")

#Create the database engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

#Create database sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

#Base class for database models
Base = declarative_base()

#Function to provide database sessions to API endpoints
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()