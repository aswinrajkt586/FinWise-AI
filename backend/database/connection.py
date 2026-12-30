# Creates the SQLAlchemy engine used to connect to MySQL.
# The database hostname is 'db' when the backend runs inside Docker Compose.

import os
from sqlalchemy import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://finwise:finwise_dev_password@localhost:3307/finwise_ai"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
