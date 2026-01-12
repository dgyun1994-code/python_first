# Snack (과자) 객체를 만든다.
# Snack은 productName, weight, price라는 속성을 가지고 있다.
# 생성자를 만들고, 생성자에서 상품명, 중량, 가격을 각각
# 초기화 할 수 있도록 만드세요.
# Snack은 displayInfo() 메서드를 가지고 있고, displayInfo 메서드를 호출하면
# 상품명, 중량, 가격이 출력된다. 

# #   Self Code
# class Snack:
#     # 속성(변수)
#     productName = ""
#     weight = 0.0
#     price = 0
    
#     # 생산자
#     def __init__(self, productName, weight, price):
#         self.productName = productName
#         self.weight = weight
#         self.price = price
    
#     # 기능(함수)
#     def displayInfo(self, productName, weight, price):
#         self.productName = productName
#         self.weight += weight
#         self.price += price
#         print(f"상품명: {self.productName}, 중량: {self.weight}(g), 가격: {self.price}(원)")

# Snack1 = Snack(productName="치토스", weight=48.9, price=1000)
# print(f"상품명: {Snack1.productName}, 중량: {Snack1.weight}(g), 가격: {Snack1.price}(원)")

# Snack1.displayInfo("새우깡", 10, 500)


#########구분줄#########

# # T Code
# class Snack:
#     productName = ""
#     weight = 0.0
#     price = 0
    
#     # 생성자의 역할 : 멤버 변수(필드)의 값을 초기화
#     # 속성에 객체가 없으면 그 객체를 설명할 수 없으므로
#     # 즉 속성은 객체를 구분하기 위한 값
#     # 생성자는 객체를 표현하기 위함
#     # 속성 + 생성자 약식 방법 : def __init__(self, productName="", weight=0.0, price=0):
#     def __init__(self, productName, weight, price):
#         self.productName = productName
#         self.weight = weight
#         self.price = price
    
#     def displayInfo(self):
#         print(f"상품명 : {self.productName}, 중량 : {self.weight}, 가격 : {self.price}")

# Snack (과자) 객체를 만든다.
# Snack은 productName, weight, price라는 속성을 가지고 있다.
# 생성자를 만들고, 생성자에서 상품명, 중량, 가격을 각각 초기화 할 수 있도록 만드세요
# Snack은 displayInfo() 메서드를 가지고있고, displayInfo 메서드를 호출하면 상품명, 중량, 가격이 출력된다.


########구분줄########
import json

class Snack :
    productName = ""
    weight = 0.0
    price = 0
    cnt = 0  # 과자의 총 갯수(클래스 변수: 모든 객체가 공유하는 변수)
    nutrition = {}

    # 생성자의 역할 : 멤버 변수(필드)의 값을 초기화
    def __init__(self, productName = "", weight = 0.0, price = 0, nutrition = {}) :
        self.productName = productName
        self.weight = weight
        self.price = price
        self.nutrition = nutrition
        Snack.cnt += 1
        

    def displayInfo(self) :
        print(f"상품명 : {self.productName}, 중량 : {self.weight}, 가격 : {self.price}, 꽈자 갯수 : {Snack.cnt}, 영양성분 : {self.nutrition}")

    def to_dict(self):
        return {"productName" : self.productName,
                "weight" : self.weight,
                "price" : self.price,
                "nutrition" : self.nutrition
                }
    
    def to_json(self, pretty=False):
        return json.dumps(
            self.to_dict(),
            ensure_ascii=True,
            indent=2 if pretty else None  # indent(들여쓰기)
        )
