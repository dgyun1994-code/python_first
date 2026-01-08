# 1 ~ 45 까지의 랜덤한 수 6개를 출력하여 로또 번호를 발생 시키는 프로그램
# 단, 한번 나왔던 값은 다시 나올 수 없다. 
# 단, 로또 추첨이 되었던 번호인지 아닌지 판단하는 함수 isDuplicate()를 작성하여, > def isDuplicate()
# 그 함수를 이용하는 방식으로 프로그램을 작성하세요.

################################################################################
# 내가 만든 로또생성기 프로그램

# import random

# def isDuplicate(a):
#     누적로또예상번호.append(로또예상번호)


# # 로또 생성기를 시작할 건지 입력
# 로또생성기_시작여부 = input("로또생성기를 시작하시겠습니까? y or n >>> ").lower()
#반복여부1 = True

# while 반복여부1:
#     if 로또생성기_시작여부 == 'y':
        
#         로또예상번호 = []
#         반복여부2 = True
#         while 반복여부2:
#             랜덤숫자 = random.randint(1, 45)
#             if 랜덤숫자 in 로또예상번호:
#                 반복여부2 = True
#             else:
#                 pass
#             로또예상번호.append(랜덤숫자)
#             if len(로또예상번호) == 6:
#                 반복여부2 = False

#         print(로또예상번호)
        
#         누적로또예상번호 = []
        
#         # isDuplicate() 함수 사용
        
#         break

#     else:
#         print("프로그램이 종료되었습니다.")
#         반복여부1 = False



#######################################################################
# # 선생님 풀이 (in 연산자 사용)
# import random

# def isDuplicate(num):
#     return num in lotto  # 있으면 True, 없으면 False

# lotto = [] # 로또 번호 저장될 리스트

# while len(lotto) < 6:  # 로또 번호가 6개가 저장될 때 까지 반복
#     num = random.randint(1, 45)  # 1~45까지의 랜덤 번호 추첨
#     isDuplicate(num)
#     if isDuplicate(num):
#         continue
#     else:  # 중복되지 않음
#         lotto.append(num)  # 저장
        
# lotto.sort()
# print('이번주 로또 번호: ', lotto)


####################################################################
# in 연산자 사용 불가 모드
# import random

# def isDuplicate(num):
#     # for i in range(len(lotto)):
#     #     if num == lotto[i]:
#     #         True
#     #     else:
#     #         False
#     real = True
#     while real:
#         if num == lotto[len(lotto):]:
#             return True
#             real = False
#         else:
#             return False
#             real = False

# lotto = []

# while len(lotto) < 6:
#     num = random.randint(1, 45)
#     lotto.append(num)
#     isDuplicate(num)
#     if isDuplicate(num):
#         continue

# lotto.sort()
# print('이번주 로또 번호: ', lotto)


##################################################################
# 선생님 풀이 (in 연산자 사용불가)
import random

def isDuplicate(num):
    i = 0
    while i < len(lotto):
        if lotto[i] == num:
            return True
        i += 1
    return False

lotto = [] # 로또 번호 저장될 리스트

while len(lotto) < 6:  # 로또 번호가 6개가 저장될 때 까지 반복
    num = random.randint(1, 45)  # 1~45까지의 랜덤 번호 추첨
    isDuplicate(num)
    if isDuplicate(num):
        continue
    else:  # 중복되지 않음
        lotto.append(num)  # 저장
        
lotto.sort()
print('이번주 로또 번호: ', lotto)