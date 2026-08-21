from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from database import engine,local_session
import models
import schemas

# creating our fastapi application
app = FastAPI()

# now creating the table
models.Base.metadata.create_all(bind=engine)

def connect_db():
    db = local_session()
    try:
        yield db
    finally:
       db.close    
        
# creating small api to test its working
@app.get("/")
def home():
    return {
        "message":"Blog api working"
    }
    
@app.post("/blogs" , response_model=schemas.BlogResponse)
def creating_blog(blog:schemas.BlogCreate ,db:Session = Depends(connect_db)):
    new_blog = models.Blog(
        title = blog.title,
        content = blog.content
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    
    return new_blog

# making get api to get all data
@app.get("/blogs" , response_model=list[schemas.BlogResponse])
def get_blogs(db:Session = Depends(connect_db)):
    return db.query(models.Blog).all()

# making get api to get one value
@app.get("/blogs/{id}" , response_model=schemas.BlogResponse)
def get_blog(id:int , db:Session = Depends(connect_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not blog:
        raise HTTPException(status_code=404 , detail= "Blog not found")
    
    return blog

# making put api
@app.put("/blogs/{id}" , response_model=schemas.BlogResponse)
def update_blog(id:int , blog:schemas.BlogCreate , db:Session = Depends(connect_db)):
    updated_blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    updated_blog.title = blog.title
    updated_blog.content = blog.content
    
    db.commit()
    return updated_blog
    
# making delete api
@app.delete("/blogs/{id}")
def delete_blog(id:int , db:Session = Depends(connect_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)  
     
    if not blog:
        raise HTTPException(status_code=404,detail="Blog not found")  
    blog.delete()
    db.commit()
    
    return {
        "message":"Blog deleted successfully"
    }