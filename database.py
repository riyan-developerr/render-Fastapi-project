# first connecting to database
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

DATABASE_URL = "postgresql://postgres:2909@localhost/blogpost"

engine = create_engine(DATABASE_URL)

Base = declarative_base()

local_session = sessionmaker(bind=engine)
