# todo 라우트 모음
# APIRouter : 경로를 기능별 파일로 구분해서 등록하기 위한 객체

from fastapi import APIRouter
from model import Todo

# db 대용으로 변수로 활용

todo_router = APIRouter()

todo_list = [
    {"id":1, "item":"환경구축"},
    {"id":2, "item":"todos api 생성"},
]

@todo_router.get("/todo")
def retrieve_todos() -> dict:
    return {"todos": todo_list}

@todo_router.post("/todo")
def add_todos(todo: Todo) -> dict:  # Todo 객체 기준 검증   id(int) item(str)   
    todo_list.append(todo)
    return {"todos": todo_list}