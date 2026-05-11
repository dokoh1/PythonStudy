# 람다 + 함수=객체 (first-class)
# 실행: python 04_lambda.py

print("=" * 50)
print("1. 람다 기본 — 한 줄짜리 익명 함수")
print("=" * 50)

square = lambda x: x * x
print(f"square(5)     = {square(5)}")

# def 와 동등
def square_def(x):
    return x * x

print(f"square_def(5) = {square_def(5)}")
print(f"같은 결과? : {square(5) == square_def(5)}")

# 여러 인자
add = lambda a, b: a + b
print(f"add(3, 4)     = {add(3, 4)}")

# 기본값도 가능
greet = lambda name, greeting="안녕": f"{greeting}, {name}"
print(f"greet('Bob')           = {greet('Bob')}")
print(f"greet('Bob', 'Hello')  = {greet('Bob', 'Hello')}")


print()
print("=" * 50)
print("2. 람다 제약 — 단일 표현식만")
print("=" * 50)

# ❌ 아래는 SyntaxError
#   bad = lambda x:
#       y = x * 2
#       return y
#
# 람다 안에선 statement(할당, return, if문 등) 사용 불가
# 단, "조건부 표현식"은 가능 (이건 expression이니까)

abs_ = lambda x: x if x >= 0 else -x
print(f"abs_(-5) = {abs_(-5)}")
print(f"abs_(7)  = {abs_(7)}")


print()
print("=" * 50)
print("3. ⭐ 람다의 진짜 활용 — 함수 인자로")
print("=" * 50)

words = ["banana", "apple", "cherry", "BLUEBERRY"]

# 정렬 키
print(f"기본          : {sorted(words)}")
print(f"길이 순       : {sorted(words, key=lambda w: len(w))}")
print(f"대소문자 무시 : {sorted(words, key=lambda w: w.lower())}")

# 객체 정렬
people = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
print(f"나이 순       : {sorted(people, key=lambda p: p[1])}")
print(f"이름 길이 역순 : {sorted(people, key=lambda p: -len(p[0]))}")


print()
print("=" * 50)
print("4. map / filter — 람다와 자주 같이")
print("=" * 50)

nums = [1, 2, 3, 4, 5]

# map — 모든 원소 변환
doubled = list(map(lambda x: x * 2, nums))
print(f"doubled = {doubled}")

# filter — 조건 맞는 것만
evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"evens   = {evens}")

# 단, 컴프리헨션이 더 파이썬다움
doubled2 = [x * 2 for x in nums]
evens2 = [x for x in nums if x % 2 == 0]
print(f"doubled (LC) = {doubled2}")
print(f"evens   (LC) = {evens2}")


print()
print("=" * 50)
print("5. 함수도 객체 — first-class citizen")
print("=" * 50)

def greet(name):
    return f"안녕, {name}"

# 변수에 할당
say_hi = greet
print(f"say_hi('Claude') = {say_hi('Claude')}")
print(f"id(greet)  = {id(greet)}")
print(f"id(say_hi) = {id(say_hi)}    (같은 객체!)")

# 리스트에 담기
operations = [str.upper, str.lower, str.title]
text = "Hello World"
for op in operations:
    print(f"  {op.__name__}: {op(text)}")

# 딕셔너리로 dispatch
import math
calculators = {
    "add":  lambda a, b: a + b,
    "sub":  lambda a, b: a - b,
    "mul":  lambda a, b: a * b,
    "div":  lambda a, b: a / b if b else None,
    "pow":  math.pow,
}

for op, func in calculators.items():
    result = func(10, 3)
    print(f"  {op:5} 10, 3 = {result}")


print()
print("=" * 50)
print("6. 함수 어트리뷰트 — 함수도 객체니까 속성 가짐")
print("=" * 50)

def my_func():
    """내가 만든 함수."""
    pass

print(f"__name__  = {my_func.__name__}")
print(f"__doc__   = {my_func.__doc__}")
print(f"__module__ = {my_func.__module__}")

# 임의 어트리뷰트 추가도 가능 (객체니까)
my_func.call_count = 0

def increment_then_run():
    my_func.call_count += 1
    my_func()

increment_then_run()
increment_then_run()
increment_then_run()
print(f"call_count = {my_func.call_count}")
