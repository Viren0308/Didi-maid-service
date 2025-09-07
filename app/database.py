from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# PostgreSQL connection URL
# Format: postgresql://username:password@host:port/database
DATABASE_URL = "postgresql://postgres:Viren%401924@localhost:5432/maid_service"

# Create the engine (connect to PostgreSQL)
engine = create_engine(DATABASE_URL)

# Create SessionLocal (used in routes to talk to DB)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all database models
Base = declarative_base()

# Dependency (used later in FastAPI routes)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
