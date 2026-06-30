# core/db.py - VERSÃO CORRETA
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

# Engine único (fora de qualquer classe ou função)

USER = os.getenv('USER')
PASSWORD = os.getenv('PASSWORD')
PORT = os.getenv('PORT')
DBNAME = os.getenv('DATABASE')
HOST = os.getenv('HOST_DB')

DATABASE_URL = os.getenv('DATABASE_URL')

if not DATABASE_URL:
    DATABASE_URL = (
        f"postgresql+psycopg2://{USER}:{PASSWORD}@{HOST}:{PORT}/{DBNAME}"
        "?sslmode=require"
    )

engine = create_engine(
    DATABASE_URL,
    pool_size=15,
    pool_pre_ping=True,  # bool, não inteiro
    echo=False
)

Base = declarative_base()

# Fábrica de sessões única
_SessionFactory = sessionmaker(bind=engine)
SessionLocal = _SessionFactory
Session = scoped_session(_SessionFactory)

def get_db():
    """Usado pelos repositories"""
    return Session()

def close_db():
    """Usado no teardown da aplicação"""
    Session.remove()