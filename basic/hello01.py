
# fastapi 서버 생성 실행

# 실행 (fastapi_9 폴더 경로기준 터미널에서 실행)
# uvicorn basic.hello01:app --reload
#   basic 폴더 안에 hello01.py 파일안에 있는 app 을 실행
#   --reload : 코드를 저장하면 서버 자동으로 재시작 (개발시....)

# 또는
# fastapi dev basic/hello01.py

# 브라우저에서 접속 경로
# http://127.0.0.1:8000
# http://127.0.0.1:8000/docs    -> Swagger UI : 자동생성된 API 문서 + 테스트
# http://127.0.0.1:8000/redoc   -> ReDoc : 읽기 좋은 API 문서
# http://127.0.0.1:8000/openapi.json    -> 문서의 원본 데이터 (OpenAPI 규격)

# 종료시 실행중인 터미널 창에서 ctrl + c

from fastapi import FastAPI

app = FastAPI()  # pastaip 앱 객체 : 서버 시작 도입부분  이 객체에 경로(라우트) 등록 

# @app.get("/") : get 방식으로 "/" 경로로 요청이 오면 담당 함수를 실행

@app.get("/") 
async def welcome()-> dict:     # 이 함수를 실행하면 return으로 dict 타입이 반환됨
    return {"message" : "Hello World"}      # fastapi -> return시 -> jsom 포멧

@app.get("/hello")
async def hello():      # 함수 안에서 await 를 사용하는 경우. (이벤트 루프에서 사용)
    return {"message" : "안녕하세요 FastAPI World"}

@app.get("/text")
async def text():       # 서버 내에서 실행이 별도 스레드에서 실행 (독립적으로 실행)
    return "그냥 문자열"

@app.get("/김보석")
async def babo():
    return {"babo" : "바보 멸치 형 >>김보석<<"}

# 리턴 : 문자열, 숫자, 리스트 ... -> json으로 변환되어 반환

@app.get("/numbers")
def numbers():
    return [1,2,3,4]

# async def
# def


# 서버 실행
# 1) uvicorn 8000번 포트로 서버 실행. 요청 대기
# 2) 브라우저 get / 요청 (requrst)
# 3) fastapi 서버가 요청 인삭 -> 경로 + 메서드가 맞는 함수를 찾아서 실행
# 4) 함수 내부코드 실행 -> return 응답값 반환 처리 -> dict 형태 반환 -> json 포멧으로 변환되어 응답
#       응답 상태 코드 http 200 ok
# 5) 등록되지 않은 경로로 요청 -> {"detail:"not found"}   응답코드 404 not found