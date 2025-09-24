from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "sqlite:///./sheets.db"
Base = declarative_base()
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

class SheetModel(Base):
    __tablename__ = "sheets"
    id = Column(Integer, primary_key=True, index=True)
    material = Column(String)
    grade = Column(String)
    surface = Column(String)
    thickness = Column(String)
    length = Column(Float)
    width = Column(Float)
    quantity = Column(Integer)
    reserved = Column(Integer, default=0)
    notes = Column(String)
    role = Column(String, default="pełny dostęp")
    created_at = Column(String)
    updated_at = Column(String)

Base.metadata.create_all(bind=engine)
