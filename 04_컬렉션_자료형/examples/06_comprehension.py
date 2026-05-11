# 컴프리헨션 — 한 줄로 컬렉션 만들기 (파이썬의 시그니처)
# 실행: python 06_comprehension.py

print("=" * 50)
print("1. 리스트 컴프리헨션 — 가장 자주 씀")
print("=" * 50)

# 옛날 방식
squares_old = []
for x in range(10):
    squares_old.append(x * x)
print(f"옛날 방식 : {squares_old}")

# 컴프리헨션 — 같은 결과
squares = [x * x for x in range(10)]
print(f"컴프리헨션: {squares}")


print()
print("=" * 50)
print("2. 필터 (조건) 추가 — if 절")
print("=" * 50)

# 짝수만
evens = [x for x in range(20) if x % 2 == 0]
print(f"짝수      : {evens}")

# 양수만 제곱
arr = [-2, -1, 0, 1, 2, 3]
pos_sq = [x*x for x in arr if x > 0]
print(f"양수 제곱 : {pos_sq}")

# 조건 두 개 — and로 연결
both = [x for x in range(50) if x % 3 == 0 and x % 5 == 0]
print(f"3과 5 배수: {both}")


print()
print("=" * 50)
print("3. 변환 (map 대체)")
print("=" * 50)

words = ["hello", "world", "python"]

upper = [w.upper() for w in words]
print(f"대문자  : {upper}")

lengths = [len(w) for w in words]
print(f"길이    : {lengths}")

with_idx = [(i, w) for i, w in enumerate(words)]
print(f"인덱스  : {with_idx}")


print()
print("=" * 50)
print("4. 조건부 표현식 (삼항)을 안에 넣기")
print("=" * 50)

# if를 표현식으로 — 모든 원소가 변환됨 (필터 X)
nums = [-2, -1, 0, 1, 2]
abs_nums = [x if x >= 0 else -x for x in nums]
print(f"절댓값    : {abs_nums}")

# 양수면 'pos', 음수면 'neg', 0이면 'zero'
labels = ["pos" if x > 0 else "neg" if x < 0 else "zero" for x in nums]
print(f"라벨링    : {labels}")

# ⚠️ 위치 차이:
# - [표현식 if 조건 else 다른표현식 for x in 데이터]   ← 변환 (모두 포함)
# - [표현식 for x in 데이터 if 조건]                  ← 필터 (조건 맞는 것만)


print()
print("=" * 50)
print("5. 중첩 — 다중 for")
print("=" * 50)

# 모든 (x, y) 쌍
pairs = [(x, y) for x in range(3) for y in range(3)]
print(f"3x3 쌍: {pairs}")

# 곱셈 표
mult = [f"{x}x{y}={x*y}" for x in range(2, 4) for y in range(1, 4)]
print(f"곱셈  : {mult}")

# 중첩 리스트 펼치기 (flatten)
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [v for row in nested for v in row]
print(f"펼치기: {flat}")


print()
print("=" * 50)
print("6. Dict 컴프리헨션")
print("=" * 50)

# {키: 값 for ...}
sq_dict = {x: x*x for x in range(5)}
print(f"제곱 dict : {sq_dict}")

# 키-값 뒤집기
inverted = {v: k for k, v in sq_dict.items()}
print(f"뒤집기   : {inverted}")

# 필터링
person = {"name": "Claude", "age": 5, "secret": "xxx", "lang": "Python"}
public = {k: v for k, v in person.items() if k != "secret"}
print(f"필터링   : {public}")


print()
print("=" * 50)
print("7. Set 컴프리헨션")
print("=" * 50)

words = ["hi", "world", "py", "hello"]
unique_lengths = {len(w) for w in words}
print(f"길이의 set: {unique_lengths}")


print()
print("=" * 50)
print("8. ⭐ 제너레이터 표현식 — () 사용 (lazy!)")
print("=" * 50)

# [] 대신 () 쓰면 generator — 메모리 안 쓰고 lazy 평가
gen = (x*x for x in range(10))
print(f"gen 자체  : {gen}")           # <generator object ...>

# sum, max 등은 generator 받으면 효율적 (전체 리스트 안 만들고 평가)
total = sum(x*x for x in range(1000000))   # 괄호 안에서 () 생략 가능
print(f"100만 제곱합 = {total}")

# 큰 데이터 다룰 때 [...] 보다 (...) 쓰면 메모리 절약


print()
print("=" * 50)
print("9. C# LINQ vs Python 컴프리헨션 비교")
print("=" * 50)

# C# LINQ:
#   var result = nums.Where(x => x > 0).Select(x => x * x).ToList();
#
# Python:
nums = [-2, -1, 0, 1, 2, 3]
result = [x*x for x in nums if x > 0]
print(f"양수만 제곱 = {result}")

# C#:
#   nums.Sum()
# Python:
print(f"합          = {sum(nums)}")

# C#:
#   nums.OrderBy(x => -x)
# Python:
print(f"내림차순     = {sorted(nums, key=lambda x: -x)}")
