from pydantic import BaseModel, Field, ValidationError
from typing import Optional


# ------------------------------------------------------------
# 문제 1. 모델 리스트가 들어간 중첩 모델
# ------------------------------------------------------------
# Song, Playlist 모델을 만드세요.
# Song : title(문자열, 1글자 이상), seconds(정수, 1 이상)
# Playlist : name(문자열), owner(문자열), songs(Song 리스트, 기본값 빈 리스트)
# 1-1) playlist_data 로 Playlist 를 만들고
# 곡 수와 전체 재생 시간을 "3곡, 12분 5초" 형태로 출력하세요.
# 1-2) 두 번째 곡의 seconds 를 0 으로 바꿔서 만들 때 오류의 loc 를 출력하세요.
# 리스트 안의 모델에서 오류가 나면 loc 에 무엇이 들어가는지 확인합니다.

class Song(BaseModel):
    title: str = Field(min_length=1)
    seconds: int = Field(ge=1)

class Playlist(BaseModel):
    name: str
    owner: str
    songs: list[Song] = Field(default_factory=list)

playlist_data = {
"name": "출근길",
"owner": "kim",
"songs": [
{"title": "봄날", "seconds": 274},
{"title": "밤편지", "seconds": 253},
{"title": "Dynamite", "seconds": 198},
],
}

o1 = Playlist(**playlist_data)

count = len(o1.songs)
mtime, stime = divmod(sum(song.seconds for song in o1.songs), 60)

print(f'{count}곡, {mtime}분 {stime}초')
print('-'*50)

playlist_data["songs"][1]["seconds"] = 0

try:
    Playlist(**playlist_data)
except ValidationError as e:
    for err in e.errors():
        print(err["loc"])


# ------------------------------------------------------------
# 문제 2. JSON 문자열로 모델 만들기
# ------------------------------------------------------------
# Reservation 모델을 만드세요.
# - customer : 문자열, 필수
# - people : 정수, 1 이상 8 이하
# - menus : 문자열 리스트, 최소 1개 이상 (Field 의 min_length 사용)
# - memo : 문자열 또는 None, 기본값 None
# 2-1) json_text 를 model_validate_json 으로 Reservation 객체로 만들고 출력하세요.
# 2-2) 2-1 객체를 memo 처럼 값이 None 인 필드는 빼고 dict 로 출력하세요.
# (model_dump 의 exclude_none)
# 2-3) bad_json 으로 만들 때 발생하는 오류를
# "필드이름 : 메시지" 형태로 모두 출력하세요.

class Reservation(BaseModel):
    customer: str
    people: int = Field(ge=1, le=8)
    menus: list[str] = Field(min_length=1)
    memo: Optional[str] = None

json_text = '{"customer": "박지성", "people": "4", "menus": ["김치찌개", "제육볶음"]}'

bad_json = '{"customer": "박지성", "people": 10, "menus": []}'

t1 = Reservation.model_validate_json(json_text)

print(t1)
print(t1.model_dump(exclude_none=True))

try:
    Reservation.model_validate_json(bad_json)
except ValidationError as e:
    for err in e.errors():
        print(f"{err['loc'][0]} : {err['msg']}")
