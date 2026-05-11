# set — 중복 없는 집합 (C++ unordered_set / C# HashSet)
# 실행: python 05_set.py

print("=" * 50)
print("1. 만들기")
print("=" * 50)

# ⚠️ 빈 set은 set() 만 가능 — {}는 빈 dict!
empty = set()
print(f"set()  = {empty}, type = {type(empty).__name__}")
print(f"{{}}    type = {type({}).__name__}    (빈 dict!)")

s = {1, 2, 3, 1, 2}                  # 중복 자동 제거 → {1, 2, 3}
from_iter = set([1, 2, 2, 3])
from_str = set("hello")              # {'h', 'e', 'l', 'o'}
from_range = set(range(5))

print(f"{{1,2,3,1,2}} = {s}")
print(f"set('hello') = {from_str}")  # 순서는 무작위로 보일 수 있음


print()
print("=" * 50)
print("2. 메서드")
print("=" * 50)

s = {1, 2, 3}
s.add(4)                              ; print(f"add(4)        → {s}")
s.add(2)                              ; print(f"add(2) (중복)  → {s}")  # 중복은 무시
s.discard(2)                          ; print(f"discard(2)    → {s}")
s.discard(99)                                                            # 없어도 에러 X

try:
    s.remove(99)                      # 없으면 KeyError
except KeyError as e:
    print(f"remove(99) → KeyError: {e}")

# 멤버십 검사 — O(1) (매우 빠름!)
print(f"1 in s     = {1 in s}")
print(f"99 in s    = {99 in s}")


print()
print("=" * 50)
print("3. 집합 연산 — 수학 기호 그대로")
print("=" * 50)

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(f"a = {a}")
print(f"b = {b}")
print(f"a | b  (합집합) = {a | b}")          # {1,2,3,4,5,6}
print(f"a & b  (교집합) = {a & b}")          # {3, 4}
print(f"a - b  (차집합) = {a - b}")          # {1, 2}
print(f"b - a  (차집합) = {b - a}")          # {5, 6}
print(f"a ^ b  (대칭차) = {a ^ b}")          # {1, 2, 5, 6}

# 메서드 형태도 동일
print(f"a.union(b)        = {a.union(b)}")
print(f"a.intersection(b) = {a.intersection(b)}")
print(f"a.difference(b)   = {a.difference(b)}")


print()
print("=" * 50)
print("4. 부분집합 / 상위집합")
print("=" * 50)

small = {1, 2}
big = {1, 2, 3, 4}

print(f"small <= big   (부분집합?) = {small <= big}")     # True
print(f"small <  big   (진부분집합?) = {small < big}")
print(f"big   >  small (진상위집합?) = {big > small}")
print(f"{{1, 9}}.isdisjoint({{2, 3}}) = {{1, 9}}.isdisjoint({{2, 3}})")  # 교집합 비었나?


print()
print("=" * 50)
print("5. 활용 — 중복 제거")
print("=" * 50)

items = [1, 2, 3, 2, 1, 4, 5, 5]

# 가장 짧은 방법 — 단, 순서 안 보장
unique = list(set(items))
print(f"set으로 dedup    = {unique}")

# 순서 보존하면서 dedup (3.7+ dict 활용)
unique_ordered = list(dict.fromkeys(items))
print(f"순서 보존 dedup  = {unique_ordered}")


print()
print("=" * 50)
print("6. 활용 — 두 리스트의 공통 / 차이")
print("=" * 50)

users_a = ["Alice", "Bob", "Charlie", "Diana"]
users_b = ["Bob", "Charlie", "Eve", "Frank"]

both = set(users_a) & set(users_b)
print(f"양쪽 다 있음  : {both}")

only_a = set(users_a) - set(users_b)
print(f"A에만 있음    : {only_a}")

either = set(users_a) | set(users_b)
print(f"둘 중 하나라도 : {either}")


print()
print("=" * 50)
print("7. frozenset — 불변 set (dict 키로 가능)")
print("=" * 50)

fs = frozenset([1, 2, 3])
print(f"frozenset       = {fs}")

# dict 키로 OK (불변이라서)
permissions = {
    frozenset([1, 2]): "read",
    frozenset([1, 2, 3]): "read+write",
}
print(f"permissions[{{1,2}}] = {permissions[frozenset([1, 2])]}")
