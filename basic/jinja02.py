# FastAPI
# 화면 view 구성용 템플릿 엔진 -> Jinja

# jinja2 패키지

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

# templates 폴더 위치
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

students = [
    {"name":"이름1", "score":91},
    {"name":"이름2", "score":82},
    {"name":"이름3", "score":63},
    {"name":"이름4", "score":54},
    {"name":"이름5", "score":60},
    {"name":"김보석", "score":1}
]

@app.get("/")
def index(request: Request, login: bool = False):
    return templates.TemplateResponse(request, "jinja02.html",
                {
                    "username": "사용자",
                    "students": students,
                    "empty_list": [],
                    "scores": {"국어":50, "영어":60, "수학":70},
                    "login": login
                })