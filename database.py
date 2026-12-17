# database.py — подключение к SQLite и сессии,
# файл настраевает подключение к базе данных 
from sqlalchemy import create_engine 
from sqlalchemy.orm import sessionmaker 
from models import Base 


DATABASE_URL = "sqlite:///./blog.db" 


engine = create_engine( 
DATABASE_URL,
connect_args={"check_same_thread": False} 
) 

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine) 
# Функция-зависимость для FastAPI (yield) 
def get_db(): 
    db = SessionLocal() 
    try: 
        yield db 
    finally: 
       db.close() 