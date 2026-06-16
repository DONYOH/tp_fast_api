"""
Configuration de la base de données SQLite avec SQLAlchemy.
Fournit une session isolée pour chaque requête HTTP reçue.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Base de données 
SQLALCHEMY_DATABASE_URL = "sqlite:///./books.db"

# L'argument check_same_thread pour SQLite
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    # Dépendance FastAPI pour injecter et fermer proprement la session SQL.
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()