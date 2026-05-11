# list — 동적 배열 (C++ vector / C# List<T>에 해당)
# 실행: python 01_list.py

print("=" * 50)
print("1. 리스트 만들기")
print("=" * 50)

empty = []
nums = [1, 2, 3, 4, 5]
mixed = [1, "hi", 3.14, True, None, [1, 2]]      # 타입 섞임 OK
from_iter = list(range(5))                         # [0, 1, 2, 3, 4]
repeated = [0] * 5                                  # [0, 0, 0, 0, 0]
nested = [[1, 2, 3], [4, 5, 6]]                    # 2차원

print(f"empty     = {empty}")
print(f"nums      = {nums}")
print(f"mixed     = {mixed}")
print(f"from_iter = {from_iter}")
print(f"repeated  = {repeated}")
print(f"nested    = {nested}")


print()
print("=" * 50)
print("2. 인덱싱 — 음수 인덱스 가능")
print("=" * 50)

a = ["a", "b", "c", "d", "e"]
print(f"a[0]  = {a[0]}")        # 'a'
print(f"a[-1] = {a[-1]}")       # 'e' — 끝에서부터
print(f"a[-2] = {a[-2]}")       # 'd'
print(f"len(a) = {len(a)}")


print()
print("=" * 50)
print("3. 메서드 — in-place 수정 (반환값 보통 None)")
print("=" * 50)

nums = [3, 1, 4]
print(f"원본:           {nums}")

nums.append(9)               ; print(f"append(9)       → {nums}")
nums.extend([2, 6])           ; print(f"extend([2,6])   → {nums}")
nums.insert(0, 100)           ; print(f"insert(0, 100)  → {nums}")
nums.remove(1)                ; print(f"remove(1)       → {nums}")
last = nums.pop()             ; print(f"pop() → {last}, → {nums}")
first = nums.pop(0)           ; print(f"pop(0) → {first}, → {nums}")

n = nums.count(4)             ; print(f"count(4)        → {n}")
i = nums.index(4)             ; print(f"index(4)        → {i}")

nums.sort()                    ; print(f"sort()          → {nums}")
nums.sort(reverse=True)        ; print(f"sort(reverse=)  → {nums}")
nums.reverse()                 ; print(f"reverse()       → {nums}")


print()
print("=" * 50)
print("4. ⚠️ sort() vs sorted() 차이")
print("=" * 50)

a = [3, 1, 4, 1, 5]

# sort() — 원본 변경, None 반환
result = a.sort()
print(f"a.sort() 반환  = {result}    (None!)")
print(f"a              = {a}        (원본이 변함)")

# sorted() — 원본 그대로, 새 리스트 반환
b = [3, 1, 4, 1, 5]
new_list = sorted(b)
print(f"sorted(b) 반환 = {new_list} (새 리스트)")
print(f"b              = {b}        (원본 그대로)")


print()
print("=" * 50)
print("5. + 와 * 연산 — 새 리스트 반환")
print("=" * 50)

a = [1, 2, 3]
b = [4, 5]
print(f"a + b   = {a + b}")        # [1, 2, 3, 4, 5]
print(f"a * 3   = {a * 3}")        # [1, 2, 3, 1, 2, 3, 1, 2, 3]
print(f"a (원본) = {a}")            # 변하지 않음


print()
print("=" * 50)
print("6. ⚠️ 리스트 합치기 — append vs extend")
print("=" * 50)

a = [1, 2, 3]
b = [4, 5]

a1 = list(a)
a1.append(b)                  # 리스트 자체를 한 원소로!
print(f"append(b)       → {a1}")    # [1, 2, 3, [4, 5]]

a2 = list(a)
a2.extend(b)                  # 원소들을 하나씩 추가
print(f"extend(b)       → {a2}")    # [1, 2, 3, 4, 5]

a3 = a + b                    # 또는 + 연산자
print(f"a + b           → {a3}")    # [1, 2, 3, 4, 5]


print()
print("=" * 50)
print("7. in 검사 / 길이")
print("=" * 50)

fruits = ["사과", "바나나", "체리"]
print(f"'사과' in fruits   → {'사과' in fruits}")
print(f"'딸기' not in fruits → {'딸기' not in fruits}")
print(f"len(fruits) = {len(fruits)}")
