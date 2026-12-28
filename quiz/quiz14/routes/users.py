
from fastapi import APIRouter, HTTPException, status
from models.users import User, UserSignIn

user_router = APIRouter()

# user_router = APIRouter(prefix="/user", tags=["User"]) 메인에서 가져올때 넣지않고 만든데서 넣을수도 있

users = {}      # {email:User}

@user_router.post("/signup")
def signup_new_user(data: User) -> dict:
    # 사용자 중복 검사
    if data.email in users:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="이미 가입된 이메일")

    users[data.email] = data # email(key) = User(data)

    return {"message":"가입 성공"}

@user_router.post("/signin")
def signin_user(user: UserSignIn) -> dict:
    # 이메일 존재여부
    if user.email not in users:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                    detail="존재하지 않는 사용자")

    # 비밀번호 일치 여부
    # db역할 users -> User -> password  == 요청정보 user -> password
    if users[user.email].password != user.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,
                                            detail="잘 못 입력함!!")

    return {"message":"로그인 성공"}

    