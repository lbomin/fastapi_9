
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

# templates 폴더 위치
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

products = [
    {"name": "키보드", "price": 35000, "soldout": False},
    {"name": "마우스", "price": 18000, "soldout": True},
    {"name": "모니터", "price": 210000, "soldout": False},
]


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"products":products})

@app.get("/about")
def about(request: Request):
    return templates.TemplateResponse(request, "about.html", {"team":["Ateam", "Bteam"]})