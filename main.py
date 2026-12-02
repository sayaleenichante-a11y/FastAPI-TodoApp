from fastapi import FastAPI,Depends, HTTPException, Path,status,Request
from TodoApp.database import  engine
from TodoApp import models
from TodoApp.router import auth,todos,admin

from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
app=FastAPI()
models.Base.metadata.create_all(bind=engine)

app.mount("/static",StaticFiles(directory="TodoApp/static"), name="static")

@app.get("/")
def test(request:Request):
    return RedirectResponse(url="/todos/todo-page",status_code=status.HTTP_302_FOUND)
    
@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(auth.router)
app.include_router(todos.router)
app.include_router(admin.router)
