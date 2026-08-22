from fastapi import FastAPI,Depends,HTTPException,Query,Request
from fastapi.security import OAuth2PasswordRequestForm
from oauth import verify_token , create_token
from fastapi.responses import JSONResponse
from database import engine,local_session
from passlib.context import CryptContext
from sqlalchemy.orm import Session
import schemas
import models

# creating our fastapi application
app = FastAPI()

# pwd context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated = "auto")
# now creating the table
models.Base.metadata.create_all(bind=engine)

# function to connect to database
def connect_db():
    db = local_session()
    try:
        yield db
    finally:
       db.close()   
       
# custom exception handler
@app.exception_handler(Exception)
def handle_exception(request:Request , exc:Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error":str(exc)
        }
    )
        
# creating small api to test its working
@app.get("/")
def home():
    return {
        "message":"Blog api working"
    }
    
# login api
@app.post("/login")
def login(form:OAuth2PasswordRequestForm = Depends()):
    # for now hardcoded values
    if form.username != "admin" or form.password != "1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
    access_token = create_token({"username":form.username})
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }
    
# protected route
# Adding data to Blog table  
@app.post("/blogs" , response_model=schemas.BlogResponse)
def creating_blog(blog:schemas.BlogCreate ,db:Session = Depends(connect_db) , user = Depends(verify_token)):
    new_blog = models.Blog(
        title = blog.title,
        content = blog.content
    )
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    
    return new_blog

# making get api to get all data
@app.get("/blogs")
def get_blogs(
    page:int = 1,
    limit:int = 5,
    search = Query(default=""),
    db:Session = Depends(connect_db)):
    
    query = db.query(models.Blog)
    if search:
        query = query.filter(models.Blog.title.ilike(f"%{search}%"))
        
    total = query.count()
    start = (page-1)*limit
    blogs = query.offset(start).limit(limit).all()
    
    return {
        "page":page,
        "limit":limit,
        "total":total,
        "data":blogs
        
    }

# making get api to get one value
@app.get("/blogs/{id}" , response_model=schemas.BlogResponse)
def get_blog(id:int , db:Session = Depends(connect_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    if not blog:
        raise HTTPException(status_code=404 , detail= "Blog not found")
    
    return blog

# making put api
@app.put("/blogs/{id}" , response_model=schemas.BlogResponse)
def update_blog(id:int , blog:schemas.BlogCreate , db:Session = Depends(connect_db), user = Depends(verify_token)):
    updated_blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    
    updated_blog.title = blog.title
    updated_blog.content = blog.content
    
    db.commit()
    return updated_blog
    
# making delete api
@app.delete("/blogs/{id}")
def delete_blog(id:int , db:Session = Depends(connect_db), user = Depends(verify_token)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    blog_check = blog.first()
    if not blog_check:
        raise HTTPException(status_code=404,detail="Blog not found")  
    blog.delete()
    db.commit()
    
    return {
        "message":"Blog deleted successfully"
    }