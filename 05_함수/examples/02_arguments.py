# 인자 종류: 위치 / 키워드 / 기본값
# 실행: python 02_arguments.py

print("=" * 50)
print("1. 위치 인자")
print("=" * 50)

def divide(a, b):
    return a / b

# 위치로 매핑 — a=10, b=2
print(f"divide(10, 2) = {divide(10, 2)}")


print()
print("=" * 50)
print("2. 키워드 인자 — 이름으로 매핑")
print("=" * 50)

print(f"divide(a=10, b=2) = {divide(a=10, b=2)}")
print(f"divide(b=2, a=10) = {divide(b=2, a=10)}    (순서 무관)")

# 위치 + 키워드 섞어 쓸 수 있음 (위치 먼저, 키워드 나중)
print(f"divide(10, b=2)   = {divide(10, b=2)}")

# ❌ 키워드 다음 위치는 안 됨
# divide(a=10, 2)  → SyntaxError


print()
print("=" * 50)
print("3. 기본값 인자")
print("=" * 50)

def greet(name, greeting="안녕", punct="!"):
    print(f"{greeting}, {name}{punct}")

greet("Claude")                            # 안녕, Claude!
greet("Claude", "Hello")                   # Hello, Claude!
greet("Claude", "Hello", ".")              # Hello, Claude.
greet("Claude", punct="?")                 # 안녕, Claude? (greeting 건너뜀)
greet(name="Bob", greeting="Yo")           # 모두 키워드


print()
print("=" * 50)
print("4. 기본값은 한 번만 평가됨 — 함정")
print("=" * 50)

import time

def show_time(now=time.time()):    # ⚠️ 정의 시점 한 번만 평가됨
    print(f"now = {now}")

show_time()
time.sleep(0.5)
show_time()                         # 같은 값! (기본값이 함수에 박혀있음)
time.sleep(0.5)
show_time()

# 매 호출마다 새로 평가하려면:
def show_time_fresh(now=None):
    if now is None:
        now = time.time()           # 호출 시점에 평가
    print(f"fresh now = {now}")

show_time_fresh()
time.sleep(0.5)
show_time_fresh()                   # 다른 값


print()
print("=" * 50)
print("5. positional-only / keyword-only (3.8+)")
print("=" * 50)

def f(a, b, /, c, d, *, e, f):
    """
    a, b: positional-only (이름으로 못 부름)
    c, d: 둘 다 OK
    e, f: keyword-only
    """
    return f"a={a}, b={b}, c={c}, d={d}, e={e}, f={f}"

print(f(1, 2, 3, 4, e=5, f=6))            # 모두 위치 + 키워드
print(f(1, 2, c=3, d=4, e=5, f=6))         # c, d 도 키워드

try:
    f(a=1, b=2, c=3, d=4, e=5, f=6)        # ❌ a, b는 positional-only
except TypeError as e:
    print(f"a=1로 부르기 → TypeError: {e}")

try:
    f(1, 2, 3, 4, 5, 6)                    # ❌ e, f는 keyword-only
except TypeError as e:
    print(f"e, f를 위치로 → TypeError: {e}")
