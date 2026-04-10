from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],    
)

class Todo(BaseModel):
    title: str
    description: str = None
    completed: bool = False
    
todos_db = []
current_id = 1

@app.get("/todos")
def get_todos():
    return {"data": todos_db}

@app.post("/todos")
def create_todo(todo: Todo):
    global current_id
    new_todo = todo.dict()
    new_todo["id"] = current_id
    todos_db.append(new_todo)
    current_id += 1
    return {"message": "Tạo thành công", "data": new_todo}

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, completed: bool):
    for todo in todos_db:
        if todo["id"] == todo_id:
            todo["completed"] = completed
            return {"message": "Cập nhật thành công", "data": todo}
    raise HTTPException(status_code=404, detail="Không tìm thấy việc á")

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for i, todo in enumerate(todos_db):
        if todo["id"] == todo_id:
            del todos_db[i]
            return {"message": "Xóa thành công"}
    raise HTTPException(status_code=404, detail="Không tìm thấy việc á")    