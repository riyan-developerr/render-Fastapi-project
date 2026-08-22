from pydantic import BaseModel

class BlogCreate(BaseModel):
    title:str
    content:str
    
class BlogResponse(BaseModel):
    id:int
    title:str
    content:str
    
class UserResponse(BaseModel):
    id:int
    username:str
    
class UserInput(BaseModel):
    username:str
    password:str
