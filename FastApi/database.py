from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql://postgres:Abhi%40963@localhost:5432/Abhisek"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush= False, bind=engine)