# is 비교의 진실 — Small Int Cache + Constant Folding
# 실행: python 09_is_caching.py

print("=" * 60)
print("1. 같은 함수/모듈 안의 리터럴 — 컴파일러가 공유")
print("=" * 60)

# 같은 코드 블록 안에서 같은 리터럴 → 컴파일러가 같은 상수로 묶음
a = 257
b = 257
print(f"a = 257, b = 257 (리터럴): a is b → {a is b}")
print(f"  id(a)={id(a)}, id(b)={id(b)}")

x = 1_000_000_000
y = 1_000_000_000
print(f"10억 리터럴 두 번: x is y → {x is y}")
print(f"  id(x)={id(x)}, id(y)={id(y)}")


print()
print("=" * 60)
print("2. 그러나 ⚠️ 런타임에 만들어진 정수는 다름")
print("=" * 60)

a = int("257")      # 문자열 파싱 → 런타임에 새 객체 생성
b = int("257")
print(f"int('257') 두 번: a is b → {a is b}")
print(f"  id(a)={id(a)}, id(b)={id(b)}")

# 연산으로 만든 것도 마찬가지
a = 200 + 57
b = 200 + 57
print(f"200+57 두 번: a is b → {a is b}    (컴파일러가 합쳐버릴 수도 있음)")

# 진짜로 깨지는 케이스
n = 257
a = n + 0           # 런타임 연산
b = n + 0
print(f"n+0 두 번:    a is b → {a is b}")


print()
print("=" * 60)
print("3. 다른 함수의 같은 리터럴 — 보통 다른 객체")
print("=" * 60)

def get_a():
    return 1_000_000

def get_b():
    return 1_000_000

x = get_a()
y = get_b()
print(f"다른 함수에서 같은 리터럴: x is y → {x is y}")
print(f"  id(x)={id(x)}, id(y)={id(y)}")


print()
print("=" * 60)
print("4. 그런데 작은 정수는 ⭐어디서나⭐ 같은 객체")
print("=" * 60)

def get_small_a():
    return 100

def get_small_b():
    return int("100")     # 런타임 생성이지만…

x = get_small_a()
y = get_small_b()
print(f"100 (작은 정수): x is y → {x is y}")
print(f"  id(x)={id(x)}, id(y)={id(y)}")

# Small Int Cache는 어디서 어떻게 만들든 같은 객체 반환

# 257은 캐시 밖
def get_257_a():
    return 257

def get_257_b():
    return int("257")

x = get_257_a()
y = get_257_b()
print(f"\n257 (캐시 밖): x is y → {x is y}    ← 깨짐!")
print(f"  id(x)={id(x)}, id(y)={id(y)}")


print()
print("=" * 60)
print("5. 정리 표")
print("=" * 60)

import textwrap
print(textwrap.dedent("""
    상황                                | 결과    | 이유
    -----------------------------------|---------|----------------------------
    같은 블록 리터럴 a=2; b=2          | is True | Small Int Cache + Folding
    같은 블록 리터럴 a=1000; b=1000    | is True | Constant Folding
    int("1000") 두 번                  | is False| 런타임 생성, 캐시 밖
    int("2") 두 번                     | is True | Small Int Cache (어디서나)
    다른 함수의 1000 리터럴            | is False| 컴파일 단위 다름
    a is None                          | is True | None은 싱글톤
"""))

print("""
규칙:
  • -5 ~ 256 → 항상 같은 객체 (Small Int Cache, 어디서든)
  • 그 외 정수 → "컴파일 시점에 같이 보이면" 합쳐질 수 있음 (구현 의존)
  • 런타임 생성 (int(), 연산 결과)이면 보통 다른 객체

→ 결론: is로 정수 비교하면 절대 안 됨. 값 비교는 ==.
""")
