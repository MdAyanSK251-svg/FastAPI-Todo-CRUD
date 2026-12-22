from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
lists = []
class Todo(BaseModel):
  id: int
  title: str
  complete:bool = False
@app.post("/todo")
def c(todo:Todo):
  lists.append(todo)
  return{
    "message":"task created succesfully",
    "todo":todo
  }


@app.get("/todo")
def r():
  return lists

@app.get("/todo/{id}")
def r(id:int):
  for todo in lists:
    if( todo.id == id):
      return{
    "message":"task fetech succesfully",
    "todo":todo
  }



@app.put("/todo/{id}")
def u(id:int,update:Todo):
    for index,todo in enumerate(lists):
       if( todo.id == id):
         update.id = id
         lists[index] = update
         return{
             "message":"task updated succesfully",
             "todo":update
           }
    return{"message":"fucking error"}

@app.delete("/todo/{id}")
def d(id:int):
    for index,todo in enumerate(lists):
       if( todo.id == id):
         lists.pop(index)
         return{
             "message":"deleted succesfully",
           }
  
    return{
    "message":"error"
  }
