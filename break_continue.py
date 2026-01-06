# # continue (현재 반복을 중지하고 다음 loop로 skip)
# for i in range(3):  # i =  0, 1, 2
#     if i == 1:
#         continue    # 쉽게 광고 스킵이라고 생각
#     else:
#         print(i)

# # break : 반복문 종료
# i = 1
# hap = 0
# while True:
#     hap += i
#     i += 1
#     if hap >= 1000:
#         break

# print(i)


# 숙제

# m_money * y * (day * (day + 1) / 24)

x = int(input("목표 금액 >>> "))# 목표 금액
y = int(input("납입 금액 >>>"))
z = int(input("연이율 >>> ")) / 100
m = 0  # 세전 변수
d = 0  # 세후 변수
q = 0
while True:
    day = 1
    m = y * z * (day * (day + 1) / 24)
    d = (m * 84.6)
    q = d + day *  y
    if x < q:
        day += 1
        
        
print(day)

