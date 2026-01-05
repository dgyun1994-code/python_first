# 중첩 if 문 예제

x = int(input("x값 입력 >>> "))
y = int(input("y값 입력 >>> "))

if x == y:
    print("x와 y가 같습니다.", "x값:", x, "y값:", y)
else:
    if x < y:
        print("x가 y 보다 작습니다.", "x값:", x, "y값:", y)
    else:
        print("x가 y 보다 큽니다.", "x값:", x, "y값:", y)

print("프로그램 종료")
