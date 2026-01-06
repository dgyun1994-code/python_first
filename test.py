# 유저에게 받아야 하는 값 ( 목표금액, 연이자율, 월납입가능금액)
target = int(input("목표금액을 설정해 주세요: "))   # 목표금액
rate = int(input("연이자율을 설정해 주세요: ")) / 100     # 연이자율
payable = int(input("월 납입 가능 금액을 설정해 주세요: "))   # 월 납입 가능 금액

# 몇 개월 적금을 들어야 목표 금액을 넘을 수 있는지(세후) 계산해 주세요.
day = 1
Completion = True
payments = 0
how_pay = 0  # 현재 금액?

while Completion: 
	if how_pay <= target:
		total_interest1 = payable * rate * (day * (day + 1) / 24)  # 총 이자율(세전)
		total_interest2 = total_interest1 + (total_interest1 * 0.154)  # 총 이자율(세후)
		payments = payable * day  # 총 납입액
		how_pay = payments + total_interest2
		day += 1
	else:
		Completion = False

print(day)
		
	
