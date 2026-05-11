# *args, **kwargs — 가변 인자 + 펼치기
# 실행: python 03_args_kwargs.py

print("=" * 50)
print("1. *args — 위치 인자를 튜플로")
print("=" * 50)

def total(*args):
    print(f"  args = {args}, type = {type(args).__name__}")
    return sum(args)

print(f"total(1, 2, 3)         = {total(1, 2, 3)}")
print(f"total(1, 2, 3, 4, 5)   = {total(1, 2, 3, 4, 5)}")
print(f"total()                = {total()}")


print()
print("=" * 50)
print("2. **kwargs — 키워드 인자를 dict로")
print("=" * 50)

def info(**kwargs):
    print(f"  kwargs = {kwargs}, type = {type(kwargs).__name__}")
    for k, v in kwargs.items():
        print(f"    {k} = {v}")

info(name="Claude", age=5, lang="Python")
print()
info(host="localhost", port=8080)


print()
print("=" * 50)
print("3. 모두 조합")
print("=" * 50)

def complex_func(a, b=10, *args, **kwargs):
    print(f"  a={a}, b={b}, args={args}, kwargs={kwargs}")

complex_func(1)
complex_func(1, 2)
complex_func(1, 2, 3, 4)
complex_func(1, 2, 3, 4, x=5, y=6)
complex_func(1, x=99)


print()
print("=" * 50)
print("4. ⭐ 호출 시 펼치기 (*list, **dict)")
print("=" * 50)

# 위치 인자 펼치기
nums = [1, 2, 3, 4]
print("print(*nums):", end=" ")
print(*nums)                                 # = print(1, 2, 3, 4)

# 키워드 인자 펼치기
config = {"sep": " / ", "end": "!\n"}
print("a", "b", "c", **config)               # = print("a","b","c",sep=" / ",end="!\n")

# 함수 호출에서 인자 통째로 전달
def f(a, b, c):
    return a + b + c

triple = (10, 20, 30)
print(f"f(*triple) = {f(*triple)}")           # = f(10, 20, 30)

kwargs = {"a": 1, "b": 2, "c": 3}
print(f"f(**kwargs) = {f(**kwargs)}")          # = f(a=1, b=2, c=3)


print()
print("=" * 50)
print("5. 활용 — 래퍼(wrapper) 함수")
print("=" * 50)

def log_call(func, *args, **kwargs):
    """어떤 함수든 받아 호출하면서 로그를 남김."""
    print(f"  → {func.__name__}({args}, {kwargs}) 호출")
    result = func(*args, **kwargs)             # 받은 인자 그대로 전달
    print(f"  ← 결과 {result}")
    return result

def add(a, b):
    return a + b

log_call(add, 3, 5)
log_call(print, "hi", "there", sep=" — ")

# 이 패턴을 데코레이터(챕터 13)로 일반화함


print()
print("=" * 50)
print("6. 실전 — 키워드 인자만 받는 설정 함수")
print("=" * 50)

def configure(**options):
    """키워드만 받음 — 잘못된 옵션은 에러로."""
    valid = {"host", "port", "debug", "timeout"}
    unknown = set(options) - valid
    if unknown:
        raise ValueError(f"알 수 없는 옵션: {unknown}")
    print(f"  설정: {options}")

configure(host="localhost", port=8080)
configure(debug=True, timeout=30)

try:
    configure(host="x", typo=True)             # 'typo'는 valid에 없음
except ValueError as e:
    print(f"  ValueError: {e}")
