# for 루프 — Python은 for-each 만 있음
# 실행: python 02_for.py

print("=" * 50)
print("1. 기본 for-each — 컬렉션을 직접 순회")
print("=" * 50)

fruits = ["사과", "바나나", "체리"]
for fruit in fruits:
    print(f"  {fruit}")


print()
print("=" * 50)
print("2. C 스타일 — range() 사용")
print("=" * 50)

print("range(5):")
for i in range(5):                    # 0, 1, 2, 3, 4
    print(f"  i = {i}")

print("\nrange(2, 8):")
for i in range(2, 8):                 # 2, 3, 4, 5, 6, 7
    print(f"  i = {i}")

print("\nrange(0, 10, 2):")            # 0, 2, 4, 6, 8 (step=2)
for i in range(0, 10, 2):
    print(f"  i = {i}")

print("\nrange(10, 0, -1):")           # 10, 9, ..., 1 (역순)
for i in range(10, 0, -1):
    print(f"  i = {i}")

# range는 list가 아니라 lazy 객체 — 메모리 효율적
print(f"\nrange(5) 자체    = {range(5)}")           # range(0, 5)
print(f"list(range(5))    = {list(range(5))}")      # [0, 1, 2, 3, 4]


print()
print("=" * 50)
print("3. enumerate — 인덱스 + 값")
print("=" * 50)

fruits = ["사과", "바나나", "체리"]

# C 스타일 (피해야 함):
print("[안 좋은 방식]")
for i in range(len(fruits)):
    print(f"  {i}: {fruits[i]}")

# Python 관용구 (권장):
print("\n[권장 — enumerate]")
for i, fruit in enumerate(fruits):
    print(f"  {i}: {fruit}")

# 시작 번호 바꾸기
print("\n[start=1]")
for i, fruit in enumerate(fruits, start=1):
    print(f"  {i}. {fruit}")


print()
print("=" * 50)
print("4. zip — 여러 컬렉션 평행 순회")
print("=" * 50)

names = ["Alice", "Bob", "Charlie"]
ages  = [30, 25, 35]
jobs  = ["엔지니어", "디자이너", "PM"]

for name, age, job in zip(names, ages, jobs):
    print(f"  {name} ({age}세, {job})")

# 길이 다르면 짧은 쪽에 맞춤
short = [1, 2]
long  = ["a", "b", "c", "d"]
print("\n[길이 다른 zip]")
for n, c in zip(short, long):
    print(f"  {n} - {c}")
# (3, 'c'), (4, 'd') 는 무시됨


print()
print("=" * 50)
print("5. 딕셔너리 순회")
print("=" * 50)

person = {"name": "Claude", "age": 5, "lang": "Python"}

print("[기본 — 키만]")
for key in person:
    print(f"  key = {key}")

print("\n[.values() — 값만]")
for value in person.values():
    print(f"  value = {value}")

print("\n[.items() — 키-값 동시 (가장 흔함)]")
for key, value in person.items():
    print(f"  {key} = {value}")


print()
print("=" * 50)
print("6. 문자열도 순회 가능")
print("=" * 50)

for ch in "Python":
    print(f"  {ch}")


print()
print("=" * 50)
print("7. 중첩 for")
print("=" * 50)

# 구구단 일부
for i in range(2, 5):
    for j in range(1, 4):
        print(f"  {i} x {j} = {i * j}")
    print("  ---")
