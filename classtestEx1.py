# 1번 문제: 계좌 클래스
#   class 생성
class BankAccount:
    # 속성(변수)
    owner = "고객님"
    balance = 0
    # deposit = 0
    # withdraw = 0
    
    # 생성자
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        print(f"{self.owner}님의 현재 잔액은 {self.balance}원 입니다.")

    # 기능(함수)
    def deposit(self, balance):   # 입금
        self.balance += balance
        print(f"{self.owner}님 {balance}원 입금하였습니다. 현재 잔액은 {self.balance}원입니다.")
    
    def withdraw(self, balance):   # 출금
        if self.balance < balance:
            print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@ Error: 출금 가능 금액을 넘었습니다 @@@@@@@@@@@@@@@@@@@@@@@@@@@@")
        else:
            self.balance -= balance
            print(f"{self.owner}님 {balance}원 출금하였습니다. 현재 잔액은 {self.balance}원입니다.")
    
    def info(self):   # 잔액 확인
        print(f"{self.owner}님의 현재 잔액은 {self.balance}원입니다.")
        
    
#   출력
owner1 = BankAccount("홍길동", 10000)
print("----------------------------------------")
owner1.deposit(5000)
print("----------------------------------------")
owner1.withdraw(80000)
print("----------------------------------------")
owner1.info()
print("----------------------------------------")

########구분줄########
print("\n" * 5) 
print("-------------------------구분줄-------------------------")
print("\n" * 5)

# 2번 문제 (학생 성적 클래스)
class Student:
    # 속성(변수)
    name = ""
    scores = []
    
    # 생성자
    def __init__(self, name, scores):
        self.name = name
        for i in range(len(scores)):
            self.scores.append(scores[i])
    
    # 기능(함수)
    def total(self):   # 총점
        total = sum(self.scores)
        print(f"{self.name}님의 총점은 {total}점입니다.")
    
    def average(self):  # 평균
        total = sum(self.scores)
        amount = len(self.scores)
        aver = float(total / amount)
        print(f"{self.name}님의 평균은 {aver}입니다.")
    
    def is_pass(self):
        total = sum(self.scores)
        amount = len(self.scores)
        aver = float(total / amount)
        if  aver >= 60:
            print(True)
        else:
            print(False)

name1 = Student("고길동", [43, 32, 33])
name1.total()
print("----------------------------------------")
name1.average()
print("----------------------------------------")
name1.is_pass()
print("----------------------------------------")


########구분줄########
print("\n" * 5) 
print("-------------------------구분줄-------------------------")
print("\n" * 5)

# 3번 문제 (사각형 클래스)
class Rectangle:
    # 속성(변수)
    width = 0.0
    height = 0.0
    
    # 생성자
    def __init__(self, width, height):
        self.width = width
    
    
