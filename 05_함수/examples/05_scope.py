# 스코프 — LEGB 규칙, global, nonlocal, 블록 스코프 함정
# 실행: python 05_scope.py

print("=" * 50)
print("1. LEGB — 이름 찾는 순서")
print("=" * 50)

x = "Global x"

def outer():
    x = "Enclosing x"
    def inner():
        x = "Local x"
        print(f"  inner: x = {x}")    # Local
    inner()
    print(f"  outer: x = {x}")        # Enclosing

outer()
print(f"  module: x = {x}")            # Global

# Built-in 까지 — len, print 등은 어디서나 보임


print()
print("=" * 50)
print("2. 함수 안에서 할당하면 — 무조건 새 local 변수")
print("=" * 50)

count = 0

def naive_increment():
    count = count + 1                  # ❌ UnboundLocalError
    # count를 할당하니 파이썬은 "이건 local" 로 판단
    # 그런데 우변에서 count를 읽으려 할 때 아직 정의 전 → 에러

try:
    naive_increment()
except UnboundLocalError as e:
    print(f"  UnboundLocalError: {e}")


print()
print("=" * 50)
print("3. global — 모듈 전역 변수 수정")
print("=" * 50)

counter = 0

def increment():
    global counter                     # 명시
    counter += 1

print(f"  before: {counter}")
increment()
increment()
increment()
print(f"  after:  {counter}")


print()
print("=" * 50)
print("4. nonlocal — 감싸는 함수 변수 수정")
print("=" * 50)

def make_counter():
    count = 0                           # enclosing scope

    def increment():
        nonlocal count                  # 바깥 함수 변수
        count += 1
        return count

    return increment

c = make_counter()
print(f"  c() = {c()}")                 # 1
print(f"  c() = {c()}")                 # 2
print(f"  c() = {c()}")                 # 3

# 새로 만들면 독립
c2 = make_counter()
print(f"  c2() = {c2()}")               # 1 (c와 별개)


print()
print("=" * 50)
print("5. ⚠️ 블록 스코프 없음 — for/if 변수가 살아있음")
print("=" * 50)

if True:
    y = 100
print(f"  if 밖: y = {y}    ← C/C++/C#이면 컴파일 에러")

for i in range(3):
    pass
print(f"  for 밖: i = {i}    ← 루프 끝나도 살아있음")

# 함수 단위로만 스코프가 나뉜다
def f():
    if True:
        local_var = "in if"
    print(f"    f 안: {local_var}")    # OK — 같은 함수 안

f()

# 함수 밖에선 못 보임
try:
    print(local_var)                    # ❌
except NameError as e:
    print(f"  함수 밖에서 local_var → NameError: {e}")


print()
print("=" * 50)
print("6. 함수 인자도 local")
print("=" * 50)

def reassign(x):
    print(f"    들어옴: x = {x}")
    x = 999                             # local 재할당
    print(f"    수정 후: x = {x}")

original = 5
reassign(original)
print(f"  바깥의 original = {original}    (변하지 않음)")

# 그러나 mutable 객체를 받으면 안 내용물은 수정 가능 (참조 공유)
def append_one(lst):
    lst.append(1)                       # 같은 리스트 객체를 수정

L = [10, 20]
append_one(L)
print(f"  L = {L}    (안 내용물은 수정됨 — 참조 공유)")


print()
print("=" * 50)
print("7. ⚠️ 클로저 + 루프 함정")
print("=" * 50)

# 흔한 실수
funcs = []
for i in range(3):
    funcs.append(lambda: i)             # ❌ 모든 람다가 같은 i를 참조

print("  실수 패턴:", [f() for f in funcs])   # [2, 2, 2] — 다 마지막 i 값

# 해결 1 — 기본값 인자에 캡처
funcs = []
for i in range(3):
    funcs.append(lambda i=i: i)         # 기본값으로 현재 i 값 박아둠

print("  올바른 방식:", [f() for f in funcs]) # [0, 1, 2]
