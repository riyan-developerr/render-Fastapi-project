from jose import jwt,JWTError
from fastapi import HTTPException , Depends
from fastapi.security import OAuth2PasswordBearer
from datetime import datetime , timedelta , timezone
import os
from dotenv import load_dotenv

load_dotenv()

# token setup
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
TOKEN_EXPIRY_TIME = os.getenv("TOKEN_EXPIRY_TIME")

# oauth setup
oauth2_schema = OAuth2PasswordBearer(tokenUrl="login")


# creating token
def create_token(data:dict):
    to_encode = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp":expiry})
    return jwt.encode(to_encode , SECRET_KEY , algorithm=ALGORITHM)
    
# verify token 
def verify_token(token:str = Depends(oauth2_schema)):
    try:
        payload = jwt.decode(token , SECRET_KEY , algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token invalid or expired"
        )