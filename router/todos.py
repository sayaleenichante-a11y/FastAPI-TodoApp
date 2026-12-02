
from typing import Annotated
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, Path, status,Request

from TodoApp.database import SessionLocal
from TodoApp import models
from .auth import get_current_user
from starlette.responses import RedirectResponse
from fastapi.templating import  Jinja2Templates

templates=Jinja2Templates(directory="TodoApp/template")
router = APIRouter( prefix='/todos',tags=['todos'])


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


db_dependency = Annotated[Session, Depends(get_db)]
 
user_dependency = Annotated[dict,Depends(get_current_user)]

# Request model
class TodoRequest(BaseModel):
    title: str = Field(min_length=3)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    complete: bool
    
def redirect_to_login():
    redirect_response=RedirectResponse(url="/auth/login-page",status_code=status.HTTP_302_FOUND)
    redirect_response.delete_cookie(key="access_token")
    return redirect_response

### pages ###
@router.get("/todo-page")
async def render_todo_page(request: Request, db: db_dependency):

    token = request.cookies.get("access_token")

    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token)
    except HTTPException:
        return redirect_to_login()

    todos = db.query(models.Todo).filter(
        models.Todo.owner_id == user.get("id")
    ).all()

    return templates.TemplateResponse(
        request,
        "todo.html",
        context={
            "todos": todos,
            "user": user
        }
    )

@router.get("/add-todo-page")
async def render_add_todo_page(request: Request):

    token = request.cookies.get("access_token")

    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token)

    except HTTPException:
        return redirect_to_login()

    return templates.TemplateResponse(
        request,
        "add-todo.html",
        context={
            "user": user
        }
    )


@router.get("/edit-todo-page/{todo_id}")
async def render_edit_todo_page(
    request: Request,
    db: db_dependency,
    todo_id: int = Path(gt=0)
):

    token = request.cookies.get("access_token")

    if not token:
        return redirect_to_login()

    try:
        user = await get_current_user(token)

    except HTTPException:
        return redirect_to_login()

    todo = db.query(models.Todo).filter(
        models.Todo.id == todo_id,
        models.Todo.owner_id == user.get("id")
    ).first()

    if todo is None:
        raise HTTPException(
            status_code=404,
            detail="Todo not found"
        )

    return templates.TemplateResponse(
        request,
        "edit-todo.html",
        context={
            "todo": todo,
            "user": user
        }
    )




###Endpoints###


# Read all todos
@router.get("/")
async def read_all(db: db_dependency,user: user_dependency):
    if user is None:
            raise HTTPException(status_code=401, detail="Unauthorized")
    return db.query(models.Todo).filter(models.Todo.owner_id == user.get("id")).all()


# Read a particular todo
@router.get("/todo/{todo_id}", status_code=status.HTTP_200_OK)
async def read_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo_model = db.query(models.Todo).filter(
        models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get("id")).first()

    if todo_model is not None:
        return todo_model

    raise HTTPException(status_code=404, detail="Todo not found")


# Create todo
@router.post("/todo", status_code=status.HTTP_201_CREATED)
async def create_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo_model = models.Todo(**todo_request.dict(), owner_id=user.get("id"))
    db.add(todo_model)
    db.commit()
    db.refresh(todo_model)
    return todo_model


# Update todo
@router.put("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(user: user_dependency, db: db_dependency, todo_request: TodoRequest, todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo_model = db.query(models.Todo).filter(
        models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get("id")).first()

    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    todo_model.title = todo_request.title
    todo_model.description = todo_request.description
    todo_model.priority = todo_request.priority
    todo_model.complete = todo_request.complete

    db.commit()


# Delete todo
@router.delete("/todo/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(user: user_dependency, db: db_dependency, todo_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    todo_model = db.query(models.Todo).filter(
        models.Todo.id == todo_id).filter(models.Todo.owner_id == user.get("id")).first()

    if todo_model is None:
        raise HTTPException(status_code=404, detail="Todo not found")

    db.delete(todo_model)
    db.commit()
    
@router.get("/users/")
async def get_users(db: db_dependency, user: user_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail="Unauthorized")
    user_table = db.query(models.Users).filter(models.Users.id == user.get("id")).first()
    return db.query(models.Users).all()
    
    
