import importlib.util
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.pool import NullPool
from config.settings import DATABASE_URL

# Normalize older postgres:// URL scheme and pick an available PostgreSQL driver
db_url = DATABASE_URL
if db_url.startswith("postgres://"):
    db_url = db_url.replace("postgres://", "postgresql://", 1)

if db_url.startswith("postgresql://"):
    if importlib.util.find_spec("psycopg2") is not None:
        db_url = db_url.replace("postgresql://", "postgresql+psycopg2://", 1)
    elif importlib.util.find_spec("psycopg") is not None:
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)

engine = create_engine(
    db_url,
    connect_args={"check_same_thread": False} if "sqlite" in db_url else {},
    poolclass=NullPool
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
