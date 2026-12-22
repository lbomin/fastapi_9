# [FastAPI 퀴즈8 - 응답 모델]

# 실행 : uvicorn quiz.quiz08:app --reload

# 회원 정보에는 비밀번호가 들어있지만, 응답에는 절대 비밀번호가 나가면 안 됩니다.

from pydantic import BaseModel
from fastapi import FastAPI, Path, status
from typing import Annotated, Optional
from fastapi.responses import JSONResponse

# 문제1)
# 모델 3개를 만드세요.
#   - UserIn  : username(str), password(str), email(str), nickname(str, 생략 가능)  → 가입 요청 바디
#   - UserOut : username, email, nickname                                         → 응답 모델
#   - UserList: users(UserOut 리스트)

class UserIn(BaseModel):
    username: str
    password: str
    email: str
    nickname: Optional[str] = None

class UserOut(BaseModel):
    username: str
    email: str
    nickname: Optional[str] = None

class UserList(BaseModel): 
    users: list[UserOut]

class UserSummary(BaseModel):
    username: str
    email_domain: str

app = FastAPI()

user_list = [
    UserIn(username="id1", password="pw1", email="111@111.com", nickname="111"),
    UserIn(username="id2", password="pw2", email="222@222.com")
]

# 문제2)
# POST /users : UserIn 으로 받아서 users 리스트에 저장하고,
# 상태 코드 201 로 저장한 회원을 응답하세요. 응답 모델은 UserOut (password 가 빠지는지 확인)
@app.post("/users", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def add_users(user:UserIn):
    user_list.append(user)
    return user

# 문제3)
# GET /users : 전체 회원을 UserList 응답 모델로 응답하세요.
@app.get("/users", response_model=UserList)
def retrieve_users() -> dict:
    return {"users": user_list}

# 문제4)
# GET /users/{username} : 회원 한 명을 UserOut 으로 응답하세요.
# nickname 을 넣지 않은 회원은 응답에 nickname 이 아예 나오지 않게 하세요. (response_model_exclude_unset)
@app.get("/users/{username}", response_model=UserOut, response_model_exclude_unset=True)
def get_users( username: Annotated[str, Path(title="user 조회시 식별자 username")] ) -> dict:
    for user in user_list:
        if user.username == username:
            return user.model_dump(exclude_unset=True)
    return JSONResponse(
    status_code=status.HTTP_404_NOT_FOUND,
    content={"message": "일치하는 user가 없습니다"}
)

# 문제5)
# GET /users/{username}/summary : 반환 타입 표기(-> 모델) 방식으로
# {"username": ..., "email_domain": "example.com"} 모양의 UserSummary 모델을 응답하세요.
@app.get("/users/{username}/summary")
def get_domain(username:Annotated[str, Path(title="email 조회시 식별자 username")]) -> UserSummary:
    for user in user_list:
        if user.username == username:
            temp = user.email.split("@")
            return UserSummary(username=username, email_domain=temp[1])
    
    return JSONResponse(
    status_code=status.HTTP_404_NOT_FOUND,
    content={"message": "일치하는 user가 없습니다"}
)
    