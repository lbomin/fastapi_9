# api.py 에서 book_router 를 prefix="/api", tags=["도서"] 로 등록하고 
# /docs 에서 경로가 어떻게 바뀌는지 확인하세요.


from fastapi import FastAPI
from book import book_router, OutOfStockError, out_of_stock_handler # todos 폴더 기준 실행 -> 동일경로에 todo.py

app = FastAPI()

app.include_router(book_router, prefix="/api", tags=["도서"])

app.add_exception_handler(OutOfStockError, out_of_stock_handler)

@app.get("/")
def welcome() -> dict:
    return {"message":"book app"}

