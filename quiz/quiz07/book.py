# 메서드	경로	기능

from fastapi import FastAPI, Path, APIRouter, Query
from typing import Annotated
from enum import Enum
from model import Book, BookUpdate

app = FastAPI()

book_router = APIRouter()

book_list = []

# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
@book_router.post("/books")
def add_book(book: Book) -> dict:
    for sv_book in book_list:
        if sv_book.id == book.id:
            return {"message":"중복된 책 입니다."}
    book_list.append(book)
    return {"message":"책 저장 성공"}

# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
@book_router.get("/books")
def retrieve_books(author: str | None = None) -> dict:
    if author is None:
        return {"books": book_list }
    
    result=[]

    for book in book_list:
        if book.author == author:
            result.append(book)
    
    return {"books": result}

# GET /books/search?keyword=파이썬 : 제목에 keyword 가 들어간 책 목록 (keyword 는 1글자 이상 필수) 
@book_router.get("/books/search")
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
@book_router.get("/books/stats")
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
@book_router.get("/books/{book_id}")
def get_book( book_id: Annotated[int, Path(title="book 조회시 식별자 id")] ) -> dict:
    
    for book in book_list:
        if book.id == book_id:
            return {"book":book}
    
    return {"message":"일치하는 book 이 없습니다"}

# PUT	/books/{book_id}	수정
@book_router.put("/books/{book_id}")
def update_book(
    book_data:BookUpdate, book_id:int ) -> dict:
    
    for book in book_list:
        if book.id == book_id:
            book.title = book_data.title
            book.author = book_data.author
            book.price = book_data.price
            book.stock = book_data.stock
            return {"message":"book update 성공"}
        
    return {"message": "업데이트실패. 존재하지 않는 ID 입니다."}

# DELETE	/books/{book_id}	삭제
@book_router.delete("/books/{book_id}")
def delete_book(book_id:int)-> dict:
    
    for book in book_list:
        if book.id == book_id:
            book_list.remove(book)
            return {"message":"삭제되었습니다."}
    
    return {"message":"삭제 실패. 존재하지 않는 id입니다."}
    




