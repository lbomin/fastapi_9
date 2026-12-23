# 메서드	경로	기능

from fastapi import FastAPI, Path, APIRouter, Query, HTTPException, status, Request
from typing import Annotated
from enum import Enum
from model import Book, BookUpdate, BookIn, BookOut, BookList, BookStats
from fastapi.responses import JSONResponse

app = FastAPI()

book_router = APIRouter()

book_list = [
    BookIn(id = 0, title = "바보책 1탄", author = "김보석", price = 1000, stock = 3),
    BookIn(id = 1, title = "바보책 2탄", author = "김보석", price = 2000, stock = 4),
    BookIn(id = 2, title = "천재책 1탄", author = "박보석", price = 4000, stock = 1),
    BookIn(id = 3, title = "천재책 2탄", author = "박보석", price = 5000, stock = 0)
]

# 검색 코드 함수화
def find_book(book_id:int) -> Book:   
    for book in book_list:
        if book.id == book_id:
            return book
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="일치하는 책이 없습니다"
    )

# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
@book_router.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book) -> dict:
    for sv_book in book_list:
        if sv_book.id == book.id:
            raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail={"message":"중복된 책 입니다."}
                )
    book_list.append(book)
    return {"message":"책 저장 성공"}

# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
@book_router.get("/books", response_model=BookList)
def retrieve_books(author: str | None = None) -> dict:
    if author is None:
        return {"books": book_list }
    
    result=[]

    for book in book_list:
        if book.author == author:
            result.append(book)
    
    return {"books": result}

# GET /books/search?keyword=파이썬 : 제목에 keyword 가 들어간 책 목록 (keyword 는 1글자 이상 필수) 
@book_router.get("/books/search", response_model=BookList)
def search_book(keyword:Annotated[str, Query(min_length=1, description="책 이름")]):
    result=[]

    for book in book_list:
        if keyword in book.title:
            result.append(book)
    
    return {"books": result}

# ※ /books/{book_id} 보다 먼저 등록해야 하는 이유를 주석으로 적으세요

# FastAPI는 등록된 순서대로 경로를 검사한다.
# /books/{book_id}가 먼저 등록되면 search를 book_id로 인식하여
# 정수 변환 오류(422)가 발생하므로 /books/search를 먼저 등록해야 한다.


# GET /books/stats : 전체 책 권수, 재고 합계, 평균 가격을 응답하세요. 
# {"count": 3, "total_stock": 12, "avg_price": 27000.0} (책이 없으면 avg_price 는 0)
@book_router.get("/books/stats", response_model=BookStats)
def state_book() -> dict:   
    total_stock = 0
    total_price = 0

    for book in book_list:
        total_stock = total_stock + book.stock
        total_price = total_price + book.price

    if len(book_list) == 0:
            avg_price = 0
    else:
        avg_price = total_price / len(book_list)
    
    return {"count": len(book_list), "total_stock": total_stock, "avg_price": avg_price}

# GET	/books/{book_id}	단건 조회
@book_router.get("/books/{book_id}", response_model=BookOut)
def get_users( book_id: Annotated[int, Path(title="책 조회시 식별자 username")] ) -> dict:
    book = find_book(book_id)
    return book.model_dump(exclude_unset=True)

# PUT	/books/{book_id}	수정
@book_router.put("/books/{book_id}")
def update_book(
    book_data:BookUpdate, book_id:int ) -> dict:
    
    book = find_book(book_id)
    book.title = book_data.title
    book.author = book_data.author
    book.price = book_data.price
    book.stock = book_data.stock
    return {"message":"book update 성공"}  

# DELETE	/books/{book_id}	삭제
@book_router.delete("/books/{book_id}", status_code=204)
def delete_book(book_id:int):
    
    book = find_book(book_id)
    book_list.remove(book)
    return

# 재고차감
@book_router.post("/books/{book_id}/order")
def out_book(book_id:int, quantity:int) -> dict:
    left = withdraw(book_id, quantity)
    return {"message": "주문 완료", "stock": left}

def withdraw(book_id: int, quantity: int) -> int:
    book = find_book(book_id)

    if quantity <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="주문 수량은 0보다 커야 합니다"
        )
    elif quantity > book.stock:
        raise OutOfStockError(book.title, book.stock)

    book.stock = book.stock - quantity
    return book.stock             

class OutOfStockError(Exception):   # 기존 Exception
    def __init__(self, title:str, stock:int):
        self.title = title
        self.stock = stock

def out_of_stock_handler(request:Request, ex : OutOfStockError):
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={"error": "OUT_OF_STOCK", "title":  ex.title, "stock": ex.stock}
    )

