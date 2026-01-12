# # 1번 문제: 계좌 클래스
# #   class 생성
# class BankAccount:
#     # 속성(변수)
#     owner = "고객님"
#     balance = 0
#     # deposit = 0
#     # withdraw = 0
    
#     # 생성자
#     def __init__(self, owner, balance=0):
#         self.owner = owner
#         self.balance = balance
#         print(f"{self.owner}님의 현재 잔액은 {self.balance}원 입니다.")

#     # 기능(함수)
#     def deposit(self, balance):   # 입금
#         self.balance += balance
#         print(f"{self.owner}님 {balance}원 입금하였습니다. 현재 잔액은 {self.balance}원입니다.")
    
#     def withdraw(self, balance):   # 출금
#         if self.balance < balance:
#             print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@ Error: 출금 가능 금액을 넘었습니다 @@@@@@@@@@@@@@@@@@@@@@@@@@@@")
#         else:
#             self.balance -= balance
#             print(f"{self.owner}님 {balance}원 출금하였습니다. 현재 잔액은 {self.balance}원입니다.")
    
#     def info(self):   # 잔액 확인
#         print(f"{self.owner}님의 현재 잔액은 {self.balance}원입니다.")
        
    
# #   출력
# owner1 = BankAccount("홍길동", 10000)
# print("----------------------------------------")
# owner1.deposit(5000)
# print("----------------------------------------")
# owner1.withdraw(80000)
# print("----------------------------------------")
# owner1.info()
# print("----------------------------------------")

# ########구분줄########
# print("\n" * 5) 
# print("-------------------------구분줄-------------------------")
# print("\n" * 5)

# # 2번 문제 (학생 성적 클래스)
# class Student:
#     # 속성(변수)
#     name = ""
#     scores = []
    
#     # 생성자
#     def __init__(self, name, scores):
#         self.name = name
#         for i in range(len(scores)):
#             self.scores.append(scores[i])
    
#     # 기능(함수)
#     def total(self):   # 총점
#         total = sum(self.scores)
#         print(f"{self.name}님의 총점은 {total}점입니다.")
    
#     def average(self):  # 평균
#         total = sum(self.scores)
#         amount = len(self.scores)
#         aver = float(total / amount)
#         print(f"{self.name}님의 평균은 {aver}입니다.")
    
#     def is_pass(self):
#         total = sum(self.scores)
#         amount = len(self.scores)
#         aver = float(total / amount)
#         if  aver >= 60:
#             print(True)
#         else:
#             print(False)

# name1 = Student("고길동", [43, 32, 33])
# name1.total()
# print("----------------------------------------")
# name1.average()
# print("----------------------------------------")
# name1.is_pass()
# print("----------------------------------------")


# ########구분줄########
# print("\n" * 5) 
# print("-------------------------구분줄-------------------------")
# print("\n" * 5)

# # 3번 문제 (사각형 클래스)
# class Rectangle:
#     # 속성(변수)
#     width = 0.0
#     height = 0.0
    
#     # 생성자
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height
    
#     # 기능(메서드)
#     def area(self):  # 사각형 넓이 공식 : 가로 * 세로
#         area = self.width * self.height
#         print(f"사각형의 넓이는 {area} 입니다.")
    
#     def perimeter(self):  # 사각형 둘레 공식 : (가로*2) + (세로*2)
#         perimeter = (self.width * 2) + (self.height * 2)
#         print(f"사각형의 둘레는 {perimeter} 입니다.")
    
#     def is_square(self):
#         if self.width == self.height:
#             print(True)
#         else:
#             print(False)

# a1 = Rectangle(4, 5)
# a1.area()
# a1.perimeter()
# a1.is_square()


# ########구분줄########
# print("\n" * 5) 
# print("-------------------------구분줄-------------------------")
# print("\n" * 5)


# # 4번 문제
# class Car:
#     # 속성(필드)
#     model = ""
#     fuel = 0
    
#     # 생성자
#     def __init__(self, model, fuel):
#         self.model = model
#         self.fuel = fuel
    
#     # 기능(메서드)
#     def refuel(self, amount):
#         self.fuel += amount
#         print(f"연료 +{amount}, 총 연료량: {self.fuel}")
    
#     def drive(self, distance):
#         if distance <= self.fuel:
#             self.fuel = self.fuel - distance
#             print(f"{distance}kg 주행하였습니다. 남은 연료량 : {self.fuel}")
#         if distance > self.fuel:
#             print(f"연료가 없어 주행할 수 없습니다. 현재 주행할 수 있는 거리는 {self.fuel}kg 입니다.")

#     def status(self):
#         print(f"현재 모델명 : {self.model}, 연료량 : {self.fuel}")


# a = Car("붕붕", 25)
# a.status()
# a.refuel(10)
# a.drive(10)
# a. status()
# a.drive(30)


# 5번 문제
class TodoList:
    # 속성(필드)
    owner = "고객"
    todos = []
    
    # 생성자
    def __init__(self, owner, todos):
        self.owner = owner
        self.todos.append(todos)
    
    # 기능(메서드)
    def add(self, *tasks):
        task = list(tasks)
        for i in tasks:
            self.todos.append(i)
        print(f"목록에 할 일이 추가되었습니다. + {task}\n현재 목록 : {self.todos}")
    
    def remove(self, *tasks):
        task = list(tasks)
        for i in tasks:
            self.todos.remove(i)
        print(f"목록에 할 일이 삭제되었습니다. -{task}\n현재 목록 : {self.todos}")
    
    def show(self):
        print("현재 할 일 목록 리스트")
        num = 0
        for i in self.todos:
            print(f"{num + 1}. {i}")
            num += 1

b = TodoList("윤대근", "파이썬 공부하기")
b.add("DB 공부하기", "수영하기")
b.add("놀기")
b.remove("놀기")
b.show()
