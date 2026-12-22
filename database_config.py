from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = "postgresql+pg8000://username:password@localhost:5432/Myprojects"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)
