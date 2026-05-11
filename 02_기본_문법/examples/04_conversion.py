# 형 변환 (Type Conversion) 실습
# 실행: python 04_conversion.py

print("=" * 50)
print("1. 명시적 변환 — 함수 호출")
print("=" * 50)

# str → int
print(f"int('42')      = {int('42')}")
print(f"int('-7')      = {int('-7')}")
print(f"int('  10  ')  = {int('  10  ')}")  # 공백은 알아서 무시

# float → int (소수점 버림 — 반올림 X)
print(f"int(3.7)       = {int(3.7)}")        # 3
print(f"int(-3.7)      = {int(-3.7)}")       # -3 (0 방향 절단)

# 진법 변환
print(f"int('ff', 16)  = {int('ff', 16)}")   # 16진수 → 255
print(f"int('1010', 2) = {int('1010', 2)}")  # 2진수 → 10
print(f"hex(255)       = {hex(255)}")         # → '0xff'
print(f"bin(10)        = {bin(10)}")          # → '0b1010'
print(f"oct(8)         = {oct(8)}")           # → '0o10'


print()
print("=" * 50)
print("2. 형 변환 함정")
print("=" * 50)

# int("3.14") 안 됨!
try:
    int(33.14)
except ValueError as e:
    print(f"int('3.14') → ValueError: {e}")

# 두 단계로 우회
print(f"int(float('3.14')) = {int(float('3.14'))}")

# 'abc' + 1 안 됨!
try:
    "abc" + 1
except TypeError as e:
    print(f"'abc' + 1 → TypeError: {e}")

# 명시적으로 변환
print(f"'abc' + str(1) = {'abc' + str(1)}")

# C/C++식 자동 형변환은 거의 없음 — Python은 보수적


print()
print("=" * 50)
print("3. 암묵적 변환 — 숫자끼리만")
print("=" * 50)

print(f"1 + 2.0   = {1 + 2.0}")        # 3.0 (int → float)
print(f"True + 1  = {True + 1}")       # 2   (bool → int)
print(f"1 + True  = {1 + True}")       # 2

# 문자열-숫자 자동 변환은 없다
# print("개수: " + 5)              # ❌
print("개수: " + str(5))            # ✅
# 더 좋은 방법: f-string
print(f"개수: {5}")


print()
print("=" * 50)
print("4. bool() — Truthy / Falsy 확인")
print("=" * 50)

falsy_examples = [False, 0, 0.0, "", [], {}, (), None]
truthy_examples = [True, 1, -1, 0.1, "hi", " ", [0], {0: 0}]

print("Falsy (bool()이 False):")
for v in falsy_examples:
    print(f"  bool({v!r:>10}) = {bool(v)}")

print()
print("Truthy (bool()이 True):")
for v in truthy_examples:
    print(f"  bool({v!r:>10}) = {bool(v)}")


print()
print("=" * 50)
print("5. 컬렉션 변환")
print("=" * 50)

print(f"list('abc')         = {list('abc')}")          # ['a', 'b', 'c']
print(f"tuple([1, 2, 3])    = {tuple([1, 2, 3])}")    # (1, 2, 3)
print(f"set([1, 1, 2, 3])   = {set([1, 1, 2, 3])}")   # 중복 제거: {1, 2, 3}
print(f"list(range(5))      = {list(range(5))}")       # [0, 1, 2, 3, 4]
