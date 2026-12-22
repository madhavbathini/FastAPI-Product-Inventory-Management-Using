from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql+pg8000://postgres:Radha$$336611@localhost:5432/Myprojects"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
