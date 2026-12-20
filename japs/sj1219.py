# --------------------------------------------------
# 개념 확인
# --------------------------------------------------

# [문제 1] 아래 기능에 알맞은 HTTP 메서드를 적으세요.

# - 가계부 내역 전체 조회 : get
# - 가계부 내역 추가 : post
# - 3번 내역의 내용 변경 : patch
# - 3번 내역 삭제 : delete


# [문제 2] 아래 요청에서 3, food, {"title": "점심"} 은 각각
# 경로 매개변수, 쿼리 매개변수, 요청 바디 중 무엇인가요?

# PUT /expenses/3?category=food
# {"title": "점심"}

# - 3 : 경로 매개변수
# - food : 쿼리 매개변수
# - {"title": "점심"} : 요청 바디


# [문제 3] 아래 모델로 1)~4) 를 만들면 성공할까요, 실패할까요?
# 성공하면 저장되는 값도 적으세요.

# class Expense(BaseModel):
# title: str
# amount: int = Field(gt=0)
# memo: str | None = None

# 1) Expense(title="커피", amount="4500") 문자, 정수
# 2) Expense(title="커피", amount=0) 정수 최소값 미달로 오류
# 3) Expense(title="커피", amount=4500, memo=None) 문자, 정수
# 4) Expense(title=4500, amount=4500) 문자에 숫자열 입력으로 오류


# [문제 4] Field(gt=0) 과 Field(ge=0) 의 차이를 적으세요.
# 0초과와 0이상의 차이


# [문제 5] FastAPI 가 요청을 검증하다가 실패하면 어떤 상태 코드를 응답하나요?
# 위 3번의 2) 처럼 바디 값이 잘못된 요청을 보냈을 때
# 응답의 detail 안에서 어떤 필드가 잘못됐는지는 어디를 보면 알 수 있나요?
# 422 응답코드 반환, loc 보기


# [문제 6] 아래 두 코드의 차이를 설명하세요.
# /tags?tag=a&tag=b 로 요청하면 각각 결과가 어떻게 되나요?

# async def tags(tag: list[str] = []) -> dict: ...
# [] 빈 리스트

# async def tags(tag: Annotated[list[str], Query()] = []) -> dict: ...
# ['a', 'b']


# [문제 7] APIRouter 를 쓰는 이유를 적고, 라우터를 앱에 연결하는 코드를 적으세요.
# API 경로(엔드포인트)가 많아질 때 기능이나 도메인별(예: 회원, 가계부, 게시판  
#  등)로 파일을 분리해 관리함으로써 코드의 가독성과 유지보수성을 높이기 위해 사용.

# [문제 8] 아래 순서로 라우트를 만들면 /expenses/summary 요청이 어떻게 될까요?
# 이유와 고치는 방법을 적으세요.

# @router.get("/expenses/{expense_id}")
# async def get_expense(expense_id: int) -> dict: ...

# @router.get("/expenses/summary")
# async def get_summary() -> dict: ...

# 결과: 422 검증 오류(Unprocessable Entity)가 발생한다.

# 발생 원인: FastAPI는 라우터를 위에서 아래 순서대로 매칭하는데, 위에 먼저 등록된 /expenses/{expense_id}가 "summary"를 expense_id 경로 매개변수로 먼저 가로챈다. 이때 expense_id: int 타입 검증에서 "summary"(문자열)를 정수(int)로 변환하지 못해 422 오류가 발생한다.

# 해결 방법: 구체적인 고정 경로(/expenses/summary)를 동적 경로 매개변수(/expenses/{expense_id})보다 위쪽에 먼저 작성한다.