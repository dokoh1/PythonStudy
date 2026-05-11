# def 기본, return, docstring, 다중 반환
# 실행: python 01_basic.py

print("=" * 50)
print("1. 가장 단순한 함수")
print("=" * 50)

def greet(name):
    print(f"안녕, {name}!")

greet("Claude")


print()
print("=" * 50)
print("2. return — 명시적/암묵적")
print("=" * 50)

def add(a, b):
    return a + b              # 명시적

def silent():
    pass                       # return 없음 → None 자동 반환

print(f"add(3, 5)   = {add(3, 5)}")
print(f"silent()    = {silent()}")
print(f"type 확인   = {type(silent())}")


print()
print("=" * 50)
print("3. Docstring")
print("=" * 50)

def power(base, exp=2):
    """base를 exp 제곱한 값을 반환한다.

    Args:
        base: 밑.
        exp: 지수 (기본 2).

    Returns:
        base ** exp.
    """
    return base ** exp

print(f"power(3) = {power(3)}")
print()
print("--- power.__doc__ ---")
print(power.__doc__)


print()
print("=" * 50)
print("4. 여러 값 반환 — 튜플")
print("=" * 50)

def divmod_(a, b):
    return a // b, a % b      # 괄호 없이 콤마로 튜플

result = divmod_(17, 5)
print(f"반환     = {result}, type = {type(result).__name__}")

q, r = divmod_(17, 5)         # 언패킹
print(f"q={q}, r={r}")


print()
print("=" * 50)
print("5. namedtuple로 더 명시적인 다중 반환")
print("=" * 50)

from collections import namedtuple
Stats = namedtuple("Stats", ["count", "total", "avg"])

def analyze(nums):
    """숫자 리스트의 통계."""
    n = len(nums)
    s = sum(nums)
    return Stats(n, s, s / n if n else 0)

r = analyze([3, 1, 4, 1, 5, 9, 2, 6])
print(f"개수 = {r.count}")
print(f"합   = {r.total}")
print(f"평균 = {r.avg:.2f}")


print()
print("=" * 50)
print("6. 조기 반환 (early return)")
print("=" * 50)

def safe_divide(a, b):
    if b == 0:
        return None              # 조건 안 맞으면 즉시 반환
    return a / b

print(f"safe_divide(10, 2)  = {safe_divide(10, 2)}")
print(f"safe_divide(10, 0)  = {safe_divide(10, 0)}")


print()
print("=" * 50)
print("7. 함수 안에 함수 정의 가능")
print("=" * 50)

def outer():
    def helper(x):
        return x * 2
    return helper(5) + helper(10)

print(f"outer() = {outer()}")
