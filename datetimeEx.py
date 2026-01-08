# 날짜를 사용자에게 입력 받는다. (년(4자리)/월/일 형식)
# 오늘 날짜까지 몇일 지났는지 출력한다. 

from datetime import datetime, date, time, timedelta

# user_date = input("비교를 원하시는 날짜를 입력해주세요 (형식: yyyy/mm/dd)\n>>> ")

# date_strptime_user = datetime.strptime(f"{user_date}", "%Y/%m/%d")
# print(date_strptime_user)
# today = date.today()

# date_strptime_today = datetime.strptime(f"{today}", "%Y/%m/%d")

# print(today - date_strptime_user)


userInputStr = input('날짜 입력 (년(4자리)/월/일)')
print(userInputStr)

tmpList = userInputStr.split('/')
print(tmpList)

userInputDate = date(int(tmpList[0]), int(tmpList[1]), int(tmpList[2]))
print(userInputDate)

today = date.today()

diffDays = (today - userInputDate).days

print(diffDays, "일 지났습니다!")
