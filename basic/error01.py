
from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import ResponseValidationError
from pydantic import BaseModel

app = FastAPI()

stock = {"apple":3, "banana":0}

# 1. HTTPException 세팅 + header 세팅 가능
@app.get("/fruits/{name}")
def get_fruit(name:str) -> dict:
    if name not in stock:
        #raise HTTPException(status_code=404)
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="없는 상품입니다",
            headers={"X-Error":"fruit not found"}
        )
    
    return {"name":name, "stock":stock[name]}

# 2. 사용자 정의 예외 클래스
class OutOfStockError(Exception):   # 기존 Exception
    def __init__(self, name:str):
        self.name = name

# 3. 예외 처리기 등록 : 특정 Error(exception) 이 발생하면 예외처리를 담당하시오
@app.exception_handler(OutOfStockError) # OutOfStockError 발생하면 이 함수를 실행
def out_of_stock_handler(request:Request, ex : OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error":"OUT_OF_STOCK", "message": ex.name + " 재고가 없음"
                    , "path":request.url.path}
    ) 

@app.get("/bugtest")
def bugtest(name:str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfStockError(name)
    return stock[name]


@app.post("/fruis/{name}/buy")
def buy_ftuit(name:str) -> dict:
    # 과일 구매
    # 구매 후 남은 잔여재고 응답
    left = buy(name)
    return {"message":name + " 구매완료", "left":left}

def buy(name:str) -> int:
    if stock.get(name, 0) <= 0:
        raise OutOfStockError(name) # 못찾거나 재고 없으면 raise
    stock[name] = stock[name] - 1   # 구매했다는 가정. 재고 하나 뺌
    return stock[name]              # 남은 재고

# 4. 요청 -> Model 제약 -> 검증
# 422(검증오류)     RequestValidationError

class Order(BaseModel):
    name:str
    quantity:int

@app.post("/orders")
def create_order(order:Order):
    return {"order":order}

@app.exception_handler(ResponseValidationError)
def request_Validation_handler(request:Request, ex:ResponseValidationError):
    errors = []
    for err in ex.errors():
        errors.append({"field": ".".join(str(x) for x in err["loc"]), "message":err["msg"]})
        # order name    order.name
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"message":"잘못된 요청임. 요청값 확인좀", "errors":errors}
    )

# 5. 500 Internal Server Error
@app.get("/bug")
def bug():
    return 0/0

# @app.exception_handler(Exception)
# @app.exception_handler(ZeroDivisionError)
