# 클로저 — 데코레이터(챕터 13)의 기반
# 실행: python 06_closure.py

print("=" * 50)
print("1. 가장 기본 클로저")
print("=" * 50)

def make_greeter(greeting):
    def greet(name):
        return f"{greeting}, {name}!"   # greeting을 '가둠' (closed over)
    return greet

hi = make_greeter("Hi")
hello = make_greeter("Hello")

print(hi("Claude"))           # Hi, Claude!
print(hello("Bob"))           # Hello, Bob!
print(hi("Alice"))            # Hi, Alice!  (greeting='Hi' 기억됨)


print()
print("=" * 50)
print("2. 카운터 — 상태를 가진 함수")
print("=" * 50)

def make_counter(start=0):
    count = start
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

c1 = make_counter()
print(f"c1: {c1()}, {c1()}, {c1()}")          # 1, 2, 3

c2 = make_counter(100)                          # 새 클로저, 독립
print(f"c2: {c2()}, {c2()}, {c2()}")          # 101, 102, 103

print(f"c1 다시: {c1()}")                       # 4 — c2와 독립


print()
print("=" * 50)
print("3. 함수 팩토리")
print("=" * 50)

def power(n):
    """x ^ n 을 계산하는 함수를 반환."""
    return lambda x: x ** n

square = power(2)
cube = power(3)
quartic = power(4)

print(f"square(5) = {square(5)}")
print(f"cube(3)   = {cube(3)}")
print(f"quartic(2) = {quartic(2)}")


print()
print("=" * 50)
print("4. 클로저로 캡슐화 — 비공개 상태")
print("=" * 50)

def make_account(balance=0):
    """계좌 — balance에 직접 접근 못 하게 클로저로 감춤."""

    def deposit(amount):
        nonlocal balance
        balance += amount
        return balance

    def withdraw(amount):
        nonlocal balance
        if amount > balance:
            return None
        balance -= amount
        return balance

    def get_balance():
        return balance

    # 함수들을 dict로 묶어 반환
    return {
        "deposit": deposit,
        "withdraw": withdraw,
        "balance": get_balance,
    }

acc = make_account(1000)
print(f"  초기 잔액: {acc['balance']()}")
print(f"  500 입금: {acc['deposit'](500)}")
print(f"  200 출금: {acc['withdraw'](200)}")
print(f"  현재 잔액: {acc['balance']()}")
print(f"  10000 출금 시도: {acc['withdraw'](10000)}")  # None — 잔액 부족
print(f"  최종 잔액: {acc['balance']()}")

# acc.balance 같은 직접 접근은 불가능 — balance는 클로저에 갇힘


print()
print("=" * 50)
print("5. 데코레이터 맛보기 — 챕터 13 예고")
print("=" * 50)

import time

def timing(func):
    """함수 실행 시간 재는 wrapper."""
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"  {func.__name__} took {elapsed*1000:.2f}ms")
        return result
    return wrapper

# 직접 사용 (데코레이터 문법 @ 없이)
def slow_sum(n):
    return sum(range(n))

timed_sum = timing(slow_sum)
result = timed_sum(1_000_000)
print(f"  결과: {result}")

# @timing 문법은 이거랑 정확히 같은 일을 함:
#   @timing
#   def slow_sum(n): ...
#   ↓
#   slow_sum = timing(slow_sum)
