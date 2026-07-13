from sqlalchemy import create_engine

from sqlalchemy.orm import sessionmaker,declarative_base


DATABSE_URL = "mysql+pymysql://root:04122007@localhost:3306/student_db"

engine = create_engine(DATABSE_URL)
LocalSession = sessionmaker(autoflush=False,autocommit = False,bind=engine)

Base = declarative_base()