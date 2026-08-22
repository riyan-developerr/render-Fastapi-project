# now creating model for our tables in database
from sqlalchemy import String,Integer,Column,Text
from database import Base

class Blog(Base):
    __tablename__ = "Blogs"
    
    id = Column(Integer, primary_key=True,index=True)
    title = Column(String)
    content = Column(Text)
    
# model for user validation
class User(Base):
    __tablename__ = "Users"
    
    id = Column(Integer , primary_key=True , index= True)
    username = Column(String)
    hashed_password = Column(String)
