# # 주방을 꾸미려고 한다.
# # 아래 개념에 맞춰서 클래스를 만들고 각각 필요에 따라 필드변수와 메소드가 필요하다면?
# # (각 메소드의 내부 기능 구현이 정확하게 안되어도, 선언만 있어도 인정합니다.)
# # 어떤 식의 구성으로 만들수 있을지 작성해보시오.
# # (*구성부품 여부등 클래스들과의 관계 고려)

from pydantic import BaseModel

# # 주방공간
# # - 공간이 몇평인지
# # - 벽지색상이 어떤지
# # - 층고가 얼마나 되는지

class Kitchen(BaseModel):
    def __init__(self, area, wallpaper_color, ceiling_height):
        self.area = area
        self.wallpaper_color = wallpaper_color
        self.ceiling_height = ceiling_height

# # 냉장고
# # - 어느 브랜드인지
# # - 몇리터 짜리인지
# # - 전원을 켤수 있다
# # - 온도조절을할수있다(온도 up 또는 온도 down)
# # - 문이 몇개인지

class Refrigerator:
    def __init__(self, brand, capacity):
        self.brand = brand
        self.capacity = capacity

    def power_on(self):
        print("전원 켜짐")

    def temp_up(self):
        pass

# # 냉동실안에 얼음 트레이
# # - 몇구짜리인지
# # - 얼마인지

# 클래스	IceTray
# 	구 개수	slot_count
# 	가격	price

# # 가스렌지
# # - 화구가 몇인지
# # - 어디 브랜드인지
# # - 가격이 얼마인지
# # - 불을 켠다
# # - 불을 끈다
# # - 불세기르 조절한다.

# 클래스	GasStove
# 	화구 개수	burner_count
# 	브랜드	brand
# 	가격	price
# 	불 켜기	ignite()
# 	불 끄기	extinguish()
# 	불 세기	flame_level
# 	불 세기 조절	adjust_flame()

# # 싱크대
# # - 가로, 세로, 깊이 사이즈
# # - 색상
# # - 재질

# 클래스	Sink
# 	가로	width
# 	세로	length
# 	깊이	depth
# 	색상	color
# 	재질	material

# # 쓰레기통
# # (*주방에 여러개가 있다)
# # - 몇리터
# # - 색상
# # - 용량이 몇퍼센트나 찼는지
# # - 쓰레기를 채운다
# # - 쓰레기통을 연다
# # - 쓰레기통을 닫는다
# # - 쓰레기통을 비운다

# 클래스	TrashCan
# 	용량	capacity
# 	색상	color
# 	채워진 비율	fill_percent
# 	쓰레기 채우기	add_trash()
# 	열기	open()
# 	닫기	close()
# 	비우기	empty()

# # 컵
# # (*주방에 여러개가 있다)
# # - 용량
# # - 재질
# # - 색상

# 클래스	Cup
# 	용량	capacity
# 	재질	material
# 	색상	color