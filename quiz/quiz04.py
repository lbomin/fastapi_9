
from enum import Enum
from typing import Annotated, Optional
from fastapi import FastAPI, Path, Query

app = FastAPI()

students = [
    {"id": 1, "name": "김민수", "grade": 1, "score": 88},
    {"id": 2, "name": "이영희", "grade": 2, "score": 95},
    {"id": 3, "name": "박철수", "grade": 2, "score": 72},
    {"id": 4, "name": "김민지", "grade": 3, "score": 91},
    {"id": 5, "name": "최지훈", "grade": 1, "score": 65},
]


# 문제 1. 학년별 학생 필터링

@app.get("/students")
def get_students(grade: int | None = None) -> list:
    result = []

    if grade is None:
        return students
    else:
        for student in students:
            if student["grade"] == grade:
                result.append(student)

    return result


# 문제 2. 학생 ID 조회

@app.get("/students/{student_id}")
def get_student(student_id: Annotated[int,
                Path(title="ID검증", description="ID는 1 이상만 허용", ge=1)]) -> dict:
    for student in students:
        if student["id"] == student_id:
            return student

    return {"message": "학생이 없습니다"}


# 문제 3. 이름 검색

@app.get("/students/search/name")
def search_students(keyword: Annotated[str,
                Query(title="이름", description="2글자 이상 입력하세요", min_length=2)]) -> dict:
    result = [student for student in students if keyword in student["name"]]

    return {"keyword": keyword, "result": result}


# 문제 4. 성적 순위 조회

@app.get("/students/top/{count}")
def get_top_students(count: int, reverse: bool = False) -> list:
    result = sorted(students, key=lambda p: p["score"], reverse=not reverse)

    return result[:count]


# 문제 5. Enum 계산기

class Op(str, Enum):
    add = "add"
    sub = "sub"
    mul = "mul"
    div = "div"


@app.get("/calc/{op}")
def get_calc(op: Op, a: float, b: float) -> dict:
    temp1 = 0

    if op == Op.add:
        temp1 = a + b
    elif op == Op.sub:
        temp1 = a - b
    elif op == Op.mul:
        temp1 = a * b
    elif op == Op.div:
        if b == 0:
            return {"message": "0으로 나눌 수 없습니다"}
        else:
            temp1 = a / b

    return {"op": op, "a": a, "b": b, "result": temp1}
