# Creates the SQLAlchemy engine used to connect to MySQL.
# The database hostname is 'db' when the backend runs inside Docker Compose.

import os
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base
from dotenv import load_dotenv

load_dotenv()

# Read database credentials from .env
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise RuntimeError("Database environment variables are missing")

# Build database connection URL
DATABASE_URL = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host="db",
    port=3306,
    database=DB_NAME
)

# Create SQLAlchemy engine
engine = create_engine(DATABASE_URL, pool_pre_ping=True)

# Shared base class for all database models
Base = declarative_base()