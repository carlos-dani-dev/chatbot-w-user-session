import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

# Use variável de ambiente para URL do banco ou use SQLite em memória/arquivo
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./chatbot.db")

# Configuração específica para SQLite
if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
else:
    # Para bancos de dados remotos (PostgreSQL, MySQL, etc.)
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    """
    Dependency para injetar sessão do banco na rota.
    Uso: def minha_rota(db: Session = Depends(get_db)):
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
