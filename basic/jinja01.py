# FastAPI
# 화면 view 구성용 템플릿 엔진 -> Jinja

# jinja2 패키지

from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from pathlib import Path
from datetime import datetime

app = FastAPI()

# templates 폴더 위치 : 현재 실행하는 이 파일(app)의 경로 아래 templates 폴더
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

@app.get("/")
def index(request: Request):
    context = {
        "name":"김보석",
        "age":33,
        "price":90000.345,
        "message":"바보석 진짜임",
        "html_text":"<h1>바보석</h1>",
        "fruits":["사과",'바나나',"딸기"],
        "user":{"id":"user01", "name":"username"},
        "empty":None,
        "now":datetime.now()
    }

    return templates.TemplateResponse(request, "jinja01.html", context)

# jinja 문법
#   {{ ... }}   값 출력 (변수, 계산식, 함수)
#   {% ... %}   문법 (if, for, macro, block)
#   {# ... #}   보석