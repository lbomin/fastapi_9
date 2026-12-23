# Book : id(int), title(str), author(str), price(int, 0 이상), stock(int, 기본값 0)
# BookUpdate : title, author, price, stock (수정할 때 받을 값, 모두 필수)
# /docs 에 보일 예시 데이터를 model_config 로 넣으세요

from pydantic import BaseModel, Field
from typing import Optional

class Book(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge = 0)
    stock: int = 0

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": 0,
                "title": "바보책 1탄",
                "author": "김보석",
                "price": 1000,
                "stock": 1
            }
        }
    }

class BookUpdate(BaseModel):
    title: str
    author: str
    price: int = Field(ge = 0)
    stock: int

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "바보책 2탄",
                "author": "김보석",
                "price": 1100,
                "stock": 2
            }
        }
    }

class BookIn(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge = 0)
    stock: int = 0

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": 0,
                "title": "바보책 1탄",
                "author": "김보석",
                "price": 1000,
                "stock": 1
            }
        }
    }

class BookOut(BaseModel):
    id: int
    title: str
    author: str
    price: int = Field(ge = 0)

    model_config = {
        "json_schema_extra": {
            "example": {
                "id": 0,
                "title": "바보책 1탄",
                "author": "김보석",
                "price": 1000,
            }   
        }
    }

class BookList(BaseModel): 
    books: list[BookOut]

class BookStats(BaseModel): 
    count: int
    total_stock: int
    avg_price: float