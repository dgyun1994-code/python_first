# set : 딕셔너리에서 키 부분만 있는 자료형
# 중복되지 않은 값들로 구성되며, 순서가 없다(인덱스가 없다)

nums = [1, 2, 2, 3, 3]
unique = list(set(nums))

print(nums, unique)

print('-' * 20) # 구분줄

# set은 집합 연산을 제공한다
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))  # 합집합
print(a.intersection(b))  # 교집합
print(a.difference(b))  # 차집합 (ex. a에만 있는 값)
print(a.symmetric_difference(b))  # 대칭차(ex. a와 b가 서로 다른 값)

print('-' * 20) # 구분줄

c = {3,4,2,3,5,1,2,4,4,8,5,6}  # 중복 불가, 정렬
print(c)
