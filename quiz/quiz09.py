# [FastAPI 퀴즈9 - 오류 처리]


from fastapi import FastAPI, HTTPException, status, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import ResponseValidationError
from pydantic import BaseModel

app = FastAPI()

# 실행 : uvicorn quiz.quiz9:app --reload


# 간단한 은행 계좌 API 를 만듭니다. accounts 딕셔너리를 사용하세요.
accounts = {
    "hong": 10000,
    "kim": 5000
}

# 문제1)
# GET /accounts/{owner} : 잔액을 응답하세요. {"owner": "hong", "balance": 10000}
# 없는 계좌면 HTTPException 으로 404, detail "계좌가 없습니다"
@app.get("/accounts/{owner}")
def get_money(owner:str) -> dict:
    if owner in accounts:
        return {"owner": owner, "balance": accounts[owner]}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="계좌가 없습니다"
    )

# 문제2)
# POST /accounts : 바디 {"owner": "lee", "balance": 0} 로 계좌를 만드세요. 성공하면 201.
# 이미 있는 owner 면 409, detail "이미 있는 계좌입니다"
class Accounts(BaseModel):
    owner:str
    balance:int

@app.post("/accounts", status_code=status.HTTP_201_CREATED)
def create_account(account:Accounts):
    if account.owner in accounts:
        raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="이미 있는 계좌입니다"
            )  
    accounts[account.owner] = account.balance
    return {"account":account}

# 문제3)
# POST /accounts/{owner}/withdraw?amount=5000 : 출금하세요.
#   - amount 가 0 이하이면 400, detail "출금액은 0보다 커야 합니다"
#   - 잔액보다 많으면 사용자 정의 예외 InsufficientBalanceError 를 raise 하고,
#     예외 처리기에서 400 상태 코드와
#     {"error": "INSUFFICIENT_BALANCE", "balance": 현재잔액, "requested": 요청금액} 으로 응답하세요.
@app.post("/accounts/{owner}/withdraw")
def out_money(owner:str, amount:int) -> dict:
    left = withdraw(owner, amount)
    return {"message": f'{owner}님 출금 완료. 잔액은 {left}원 입니다'}

def withdraw(owner:str, amount:int) -> int:
    if amount <= 0:
        raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="출금액은 0보다 커야 합니다"
                    )  
    elif amount > accounts[owner]:
        raise InsufficientBalanceError(accounts[owner], amount)
    accounts[owner] = accounts[owner] - amount
    return accounts[owner]              

class InsufficientBalanceError(Exception):   # 기존 Exception
    def __init__(self, balance:int, requested:int):
        self.balance = balance
        self.requested = requested

@app.exception_handler(InsufficientBalanceError)
def out_of_stock_handler(request:Request, ex : InsufficientBalanceError):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"error": "INSUFFICIENT_BALANCE", "balance": ex.balance, 
                 "requested": ex.requested}
    ) 

# 문제4)
# POST /transfer : 바디 {"sender": "hong", "receiver": "kim", "amount": 3000} 로 이체하세요.
# 보내는 사람/받는 사람이 없으면 404, 잔액이 부족하면 문제3 의 예외를 그대로 사용하세요.
# (출금 로직을 함수 withdraw(owner, amount) 로 만들어 문제3, 4 에서 같이 쓰세요)
class Transfer(BaseModel):
    sender: str
    receiver: str
    amount: int

@app.post("/transfer")
def transfer(data:Transfer):
    if data.sender not in accounts or data.receiver not in accounts:
        raise HTTPException(
                            status_code=status.HTTP_404_NOT_FOUND,
                            detail="보내는 사람/받는 사람이 없음"
                        )  

    withdraw(data.sender, data.amount)
    deposit(data.receiver, data.amount)
    return {"message": "이체 완료"}

def deposit(owner:str, amount:int) -> int:
    if amount <= 0:
        raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail="입금액은 0보다 커야 합니다"
                    )  
    accounts[owner] = accounts[owner] + amount
    return accounts[owner]  