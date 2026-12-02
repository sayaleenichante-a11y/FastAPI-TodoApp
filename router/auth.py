import os

from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from TodoApp.database import SessionLocal
from typing import Annotated
from pydantic import BaseModel
from ..models import Users
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from TodoApp import models
from fastapi.templating import Jinja2Templates

load_dotenv()

SECRET_KEY: str = os.getenv("SECRET_KEY") or ""
ALGORITHM: str = os.getenv("ALGORITHM", "HS256")

if not SECRET_KEY:
    raise ValueError("SECRET_KEY not found in .env file")
router=APIRouter(prefix="/auth",
                 tags=["auth"])

bcrypt_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
oauth2_bearer=OAuth2PasswordBearer(tokenUrl="auth/token")

# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



class createuser(BaseModel):

    username:str
    email:str
    first_name:str
    last_name:str
    password:str
    role:str
    
class token(BaseModel):
    access_token:str
    token_type:str

db_dependency = Annotated[Session, Depends(get_db)]
templates=Jinja2Templates(directory="TodoApp/template")
### pages ###
@router.get("/login-page")
def render_login_page(request:Request):
    return templates.TemplateResponse(request,"login.html",context={})

@router.get("/register-page")
def render_register_page(request:Request):
    return templates.TemplateResponse(request,"register.html",context={})
### endpoints ###


def authenticate_user(username:str,password:str,db:Session):
    user=db.query(Users).filter(Users.username==username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password,user.hashed_password):
        return False
    return user

def create_access_token(
    username: str,
    user_id: int,
    role: str,
    expires_delta: timedelta
):
    encode = {"sub": username, "id": user_id, "role": role}
    expire = datetime.utcnow() + expires_delta
    encode.update({"exp": expire})

    return jwt.encode(
        encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

async def get_current_user(
    token: Annotated[str, Depends(oauth2_bearer)]
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username: str = payload.get("sub")
        user_id: int = payload.get("id")
        user_role: str = payload.get("role")

        if username is None or user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password"
            )

        return {
            "username": username,
            "id": user_id,
            "role": user_role
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )
@router.post("/")
async def create_user(db:db_dependency, createusereq:createuser):
    createusermodel=Users(
        username=createusereq.username,
        email=createusereq.email,
        first_name=createusereq.first_name,
        last_name=createusereq.last_name,
        hashed_password=bcrypt_context.hash(createusereq.password),
        role=createusereq.role
    )
    db.add(createusermodel)
    db.commit()
    db.refresh(createusermodel)
    return createusermodel
@router.post("/token",response_model=token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
    user=authenticate_user(form_data.username,form_data.password,db)
    if not user:
        raise HTTPException(status_code=401,detail="Invalid username or password")
        
    token=create_access_token(user.username,user.id,user.role,timedelta(minutes=30))
    return {"access_token": token, "token_type": "bearer"}
