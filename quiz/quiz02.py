# 문제1)
# 도서 모델 Book 을 만드세요.
#   - title : 문자열 (필수)
#   - author : 문자열 (필수)
#   - price : 정수, 0 이상
#   - published : 정수(출판 연도), 생략하면 None
# Book(title='파이썬 코딩 도장', author='남재윤', price=32000) 을 만들어 출력하고,
# model_dump() 결과도 출력하세요.
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional

print('문제 1')
class Book(BaseModel):
    title: str
    author: str
    price : int = Field(ge=0)
    published : Optional[int] = None

t1 = Book(title='파이썬 코딩 도장', author='남재윤', price=32000)
print(t1)
print(t1.model_dump())
print('-'*50)

# title='파이썬 코딩 도장' author='남재윤' price=32000 published=None
# {'title': '파이썬 코딩 도장', 'author': '남재윤', 'price': 32000, 'published': None}


# 문제2)
# price 에 -1000 을 넣으면 어떤 오류가 나는지 try/except 로 잡아서
# 오류가 난 필드 이름과 메시지를 출력하세요.
from pydantic import ValidationError

print('문제 2')
try:
    Book(title='파이썬 코딩 도장', author='남재윤', price=-1000)
except ValidationError as e :
    print("오류발생:", e.error_count(), '개')
    for err in e.errors():
        print(' ', err['loc'], err['type'], err['msg'])

# 오류발생: 1 개
#   ('price',) greater_than_equal Input should be greater than or equal to 0
print('-'*50)


# 문제3)
# 주문 모델을 만드세요. (중첩 모델)
#   - OrderItem : name(문자열), quantity(정수, 1 이상), unit_price(정수, 0 초과)
#   - Order : order_id(정수), customer(문자열), items(OrderItem 리스트)
# 아래 딕셔너리로 Order 를 만들고, 주문 총액(수량 × 단가의 합)을 계산해서 출력하세요.
#   {"order_id": 1, "customer": "홍길동",
#    "items": [{"name": "아메리카노", "quantity": 2, "unit_price": 4500},
#              {"name": "케이크", "quantity": 1, "unit_price": 6500}]}
#   → 총액 15500

print('문제 3')
class OrderItem(BaseModel):
    name: str
    quantity: int = Field(ge=1)
    unit_price: int = Field(gt=0)

class Order(BaseModel):
    order_id: int
    customer: str
    items: list[OrderItem] = []

dict1 = {"order_id": 1, "customer": "홍길동",
            "items": [{"name": "아메리카노", "quantity": 2, "unit_price": 4500},
            {"name": "케이크", "quantity": 1, "unit_price": 6500}]}

o1 = Order(**dict1)

total = 0

for i1 in o1.items:
    temp = i1.unit_price * i1.quantity
    total += temp

print(f'총 가격: {total}')
print('-'*50)

# 문제4)
# 회원 모델 Member 를 만드세요.
#   - user_id : 문자열, 4~12 글자
#   - email : 이메일 형식 (EmailStr)
#   - age : 정수
#   - age 는 field_validator 로 14 미만이면 '14세 이상만 가입할 수 있습니다' 오류
# 올바른 값 1개, 잘못된 값 1개를 넣어서 결과를 확인하세요.

print('문제 4')
class Member(BaseModel):
    user_id : str = Field(min_length=4, max_length=12)
    email : EmailStr
    age : int

    # age 는 field_validator 로 14 미만이면 '14세 이상만 가입할 수 있습니다' 오류

    @field_validator('age')
    @classmethod
    def check_score(cls, value: int) -> int:
        if (value < 14):
            raise ValueError('14세 이상만 가입할 수 있습니다')
        return value

print('문제 4 - 정상')
t2 = Member(user_id='aidi1', email='email@email.com', age=14)
print(t2)
print('문제 4 - 이메일 오류')
t3 = Member(user_id='aidi2', email='emailemail.com', age=14)
print(t3)
print('문제 4 - 나이 부족')
t4 = Member(user_id='aidi', email='email@email.com', age=13)
print(t4)
