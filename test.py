# # 유저에게 받아야 하는 값 ( 목표금액, 연이자율, 월납입가능금액)
# target = int(input("목표금액을 설정해 주세요: "))   # 목표금액
# rate = int(input("연이자율을 설정해 주세요: ")) / 100     # 연이자율
# payable = int(input("월 납입 가능 금액을 설정해 주세요: "))   # 월 납입 가능 금액

# # 몇 개월 적금을 들어야 목표 금액을 넘을 수 있는지(세후) 계산해 주세요.
# day = 1
# Completion = True
# payments = 0
# how_pay = 0  # 현재 금액?

# while Completion: 
# 	if how_pay <= target:
# 		total_interest1 = payable * rate * (day * (day + 1) / 24)  # 총 이자율(세전)
# 		total_interest2 = total_interest1 + (total_interest1 * 0.154)  # 총 이자율(세후)
# 		payments = payable * day  # 총 납입액
# 		how_pay = payments + total_interest2
# 		day += 1
# 	else:
# 		Completion = False

# print(f"{day}개월 걸립니다.")
# print(f"{int(how_pay)}원 모읍니다.")
# print("----------------------------------------------")

# # 목표금액, 연이자율, 월납입금 입력 받기
# goal = float(input("목표금액: "))
# inter = float(input("연 이자율: ")) / 100
# pay = float(input("월납입금: "))

# # 총이자 구하기
# month = 1
# total_inter = (pay * inter * (month * (month + 1)) / 24)

# #프로그램 실행
# finish = 0
# while True:
#     if goal >= finish:
#         finish += pay + (total_inter * 0.154)
#         month += 1
#     else:
#         break
# print(f"총 {month}개월 소요, {finish}원 적금")

# 입력
goal = float(input("목표금액: "))
inter = float(input("연 이자율(%): ")) / 100
pay = float(input("월납입금: "))

month = 0

while True:
    month += 1

    # 총 납입액
    total_pay = pay * month

    # 총 이자 (세전)
    total_interest_before = pay * inter * (month * (month + 1)) / 24

    # 총 이자 (세후)
    total_interest_after = total_interest_before * (1 - 0.154)

    # 만기 수령액 (세후 기준)
    finish = total_pay + total_interest_after

    if finish >= goal:
        break

# 출력
print("====== 적금 결과 ======")
print(f"납입 개월 수: {month}개월")
print(f"총 납입액: {total_pay:,.0f}원")
print(f"총 이자(세전): {total_interest_before:,.0f}원")
print(f"총 이자(세후): {total_interest_after:,.0f}원")
print(f"만기 수령액: {finish:,.0f}원")





# # 숙제2: 각 학생의 학점 구하는 프로그램
# # credit: 학점, score: 총점, average: 평균

# student_list = [
#     ["홍길동", 56, 32, 100],
#     ["둘리", 33, 24, 55],
#     ["도우너", 77, 88, 99],
#     ["또치", 64, 32, 100]
# ]

# # 총점 구하기
# score1 = student_list[0][1] + student_list[0][2] + student_list[0][3]
# score2 = student_list[1][1] + student_list[1][2] + student_list[1][3]
# score3 = student_list[2][1] + student_list[2][2] + student_list[3][3]

# # 평균 구하기
# average1 = score1 / 3
# average2 = score2 / 3
# average3 = score3 / 3

# # 학점 구하기
# if average >= 90:
#     print(f"{student_list[0][0]}님은 A 학점입니다.")
# elif average >= 80:
#     print(f"{student_list[0][0]}님은 B 학점입니다.")
# elif average >= 70:
#     print(f"{student_list[0][0]}님은 C 학점입니다.")
# elif average >= 80:
#     print(f"{student_list[0][0]}님은 D 학점입니다.")
# else:
#     print(f"{student_list[0][0]}님은 F 학점입니다.")

