
# 연결 경로값 직접 작성
# .env 환경변수 파일에 별도로 저장하여 사용

# DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5432/practice"
# 이건 DB의 아이디, 비번이 노출되어 숨겨야할 필요성 있음

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlmodel import Session, create_engine, text

class Settings(BaseSettings):
    # .env 파일 기반으로 환경변수 활용
    # 초기 설정값 세팅
    DATABASE_URL = str = "postgresql+psycopg://postgres:1234@localhost:5432/practice"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()

                        # settings 설정된 DB 접근 경로
engine_url = create_engine(settings.DATABASE_URL, echo=True)

# 외부에서 engine 을 가져가서 개별적으로 세션을 만들어서 사용하는게 아닌,
# 요청이 오면 세션을 만들어서 넘겨주고, 응답 후 받기
def get_session():
    with Session(engine_url) as session:
        yield session
        # yield 여기까지 실행하고 이 값은 넘겨주고, 요청(사용)이 끝나면 with 블록 끝내며 닫힘

# 다른 라우트에서 session: Annotated[Session, Depends(get_session)]

# session 사용 후 commit rollback 수행