# 공통 내장 함수 + 복사 함정
# 실행: python 07_common_ops.py

print("=" * 50)
print("1. 공통 내장 함수")
print("=" * 50)

nums = [3, 1, 4, 1, 5, 9, 2, 6]

print(f"len(nums)     = {len(nums)}")
print(f"sum(nums)     = {sum(nums)}")
print(f"max(nums)     = {max(nums)}")
print(f"min(nums)     = {min(nums)}")
print(f"sorted(nums)  = {sorted(nums)}")
print(f"sorted desc   = {sorted(nums, reverse=True)}")
print(f"list(reversed) = {list(reversed(nums))}")


print()
print("=" * 50)
print("2. any / all")
print("=" * 50)

print(f"any([0,0,1,0]) = {any([0,0,1,0])}")     # True
print(f"all([1,1,1])   = {all([1,1,1])}")       # True
print(f"all([1,0,1])   = {all([1,0,1])}")       # False
print(f"any([])        = {any([])}")             # False
print(f"all([])        = {all([])}")             # True (vacuous truth)

# 활용 — 컴프리헨션과 결합
nums = [2, 4, 6, 8]
print(f"전부 짝수?     = {all(x % 2 == 0 for x in nums)}")
print(f"5보다 큰 거 있음? = {any(x > 5 for x in nums)}")


print()
print("=" * 50)
print("3. sorted with key — 매우 자주 씀")
print("=" * 50)

words = ["banana", "apple", "cherry", "BLUEBERRY"]

print(f"기본 정렬     : {sorted(words)}")
print(f"길이 순       : {sorted(words, key=len)}")
print(f"대소문자 무시  : {sorted(words, key=str.lower)}")
print(f"길이 내림차순  : {sorted(words, key=lambda w: -len(w))}")

# 튜플 / 객체 정렬
people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
print(f"나이 순       : {sorted(people, key=lambda p: p[1])}")

# 다중 키 정렬 — tuple key
data = [("apple", 3), ("banana", 1), ("apple", 1), ("cherry", 2)]
result = sorted(data, key=lambda x: (x[0], x[1]))   # 이름 → 숫자
print(f"이름→숫자     : {result}")


print()
print("=" * 50)
print("4. min/max with key")
print("=" * 50)

words = ["hi", "world", "py", "hello"]
print(f"최장 단어    : {max(words, key=len)}")
print(f"최단 단어    : {min(words, key=len)}")


print()
print("=" * 50)
print("5. ⚠️ 얕은 복사 함정")
print("=" * 50)

a = [1, 2, 3]
b = a                        # 같은 객체 참조!
b.append(4)
print(f"a = {a}    ← a도 변함")
print(f"b = {b}")
print(f"a is b: {a is b}")

# 진짜 복사
print()
a = [1, 2, 3]
b = a[:]                     # 슬라이스 복사
b.append(99)
print(f"슬라이스 복사 후 a = {a}, b = {b}")

a = [1, 2, 3]
b = list(a)                  # 생성자
print(f"list() 복사       a = {a}")

a = [1, 2, 3]
b = a.copy()                 # 메서드
print(f".copy() 복사       a = {a}")


print()
print("=" * 50)
print("6. ⚠️ 중첩 — 얕은 복사 부족")
print("=" * 50)

nested = [[1, 2], [3, 4]]
shallow = nested[:]          # 얕은 복사
shallow[0].append(99)        # 안쪽 리스트는 같은 객체!
print(f"nested[0]  = {nested[0]}    ← 변함!")
print(f"shallow[0] = {shallow[0]}")

# 깊은 복사
import copy
nested = [[1, 2], [3, 4]]
deep = copy.deepcopy(nested)
deep[0].append(99)
print(f"deepcopy 후 nested[0] = {nested[0]}    ← 변하지 않음")
print(f"            deep[0]   = {deep[0]}")
