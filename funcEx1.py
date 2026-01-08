import operator
# 사용자 정의 함수 연습 (함수 만들기, 호출 연습)

def sayHello(userName, age):
    print(f"{userName} 님 Hello!", age)
    age = age + 1
    return age

# userName = input('이름 입력 >> ')
# # print(f"{userName} 님 안녕하세요")
# age = 20
# age = sayHello(userName, age)
# print(age)

# 두개의 정수를 입력받아 각각 덧셈, 뺄셈, 나눗셈, 곱셈하는 함수로 결과를 만들어 출력.

def myAdd(a, b):
    return a + b
def mySubtract(a, b):
    # 큰수에서 작은 수 빼기
    if a < b:
        return b - a
    else:
        return a - b
def myMultiplyer(a, b):
    return a * b
def myDivider(a, b):
    if (a == 0) or (b == 0):
        print('"0"은 나눌 수 없습니다.')
    return a / b
def myExam1(a, b):
    return a ** b  # a, b 값 전달 받아서, a를 b번 곱하는 함수 반환
def myExam2(a, b):
    result = 1
    for i in range(b):
        result *= a
    return result
# def myOper(a, b, c):
#     if a == "+":
#         return operator.add(b, c)
#     elif a == "-":
#         return operator.sub(b, c)
#     elif a == "*":
#         return operator.mul(b, c)
#     else:
#         if (b == 0) or (c == 0):
#             print('0은 나눌 수 없습니다.')
#         return operator.truediv(b, c)
def myOper(a, b, c):
	oper = ["+", "-", "*", "/"]
	oper2 = [operator.add(b, c), operator.sub(b, c), operator.mul(b, c), operator.truediv(b, c)]
	if (b == 0) or (c == 0):
		print('0은 나눌 수 없습니다.')
	for d in range(len(oper)):
		if a == oper[d]:
			return oper2[d]

def mySum(list):
    print(list)
    list[0] = 10
    return list

# myAdd(a, b)
# print(myAdd(a, b))
# print(mySubtract(a, b))
# print(myMultiplyer(a, b))
# print(myDivider(a, b))
# print(myExam1(a, b)) 
# print(myExam2(a, b))


# 0으로 나누면 나눌 수 없습니다. 출력.
# 연산자를 입력 받아서 덧셈, 뺄셈, 나눗셈, 곱셈 할 수 있도록.
oper = ["+", "-", "*", "/"]
print("사용할 연산자를 입력해주세요.")
for i in range(len(oper)):
    print(oper[i])

oper_choice = input("연산자 입력 >>> ")
a = int(input("a 입력"))
b = int(input("b 입력"))

print(myOper(oper_choice, a, b))


list = [1, 2, 3, 4, 10]
print(mySum(list))
