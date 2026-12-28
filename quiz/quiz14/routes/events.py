'''
GET/event/          전체조회
GET/event/{id}      단건조회
POST/event/new      생성
DELETE/event/{id}   단건삭제
DELETE/event/       전체삭제
'''

from fastapi import APIRouter, HTTPException, status
from models.events import Event, EventUpdate

event_router = APIRouter()

events: list[Event] = []

# response_model 지정
# -> 응답 타입 list[Event]  모델로 응답시 fastapi가 json 포멧으로 변환해서 반환
@event_router.get("/")
def get_all_events() -> list[Event]:
    return events

# prefix="/event"
@event_router.get("/{id}")
def get_event(id:int) -> Event:
    for event in events:
        if event.id == id:
            return event
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트 존재 안 함")

@event_router.post("/new", status_code=status.HTTP_201_CREATED)
def create_event(event: Event) -> dict:
    for item in events:
        if item.id == event.id:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT)
    events.append(event)
    return {"message":"이벤트 등록 완"}

@event_router.delete("/{id}")
def delete_event(id: int) -> dict:
    for event in events:
            if event.id == id:
                events.remove(event)
                return {"message":"이벤트 삭제 완"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="이벤트 존재 안 함")

@event_router.delete("/")
def delete_all_events() -> dict:
    events.clear()
    return {"message":"이벤트 전체 삭 완"}

@event_router.put("/{id}")
def update_event(
    event_data:EventUpdate, id:int ) -> Event:
    for event in events:
        if event.id == id:
            data = event_data.model_dump(exclude_unset=True)

            for key, value in data.items():
                setattr(event, key, value)

            return event
            
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)