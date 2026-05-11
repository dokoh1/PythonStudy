# 모든 연산자 카탈로그
# 실행: python 03_operators.py

print("=" * 50)
print("1. 산술 연산자 — / 와 // 차이 주의")
print("=" * 50)

a, b = 7, 2
print(f"{a} +  {b} = {a + b}")     # 9
print(f"{a} -  {b} = {a - b}")     # 5
print(f"{a} *  {b} = {a * b}")     # 14
print(f"{a} /  {b} = {a / b}")     # 3.5     ← 실수!
print(f"{a} // {b} = {a // b}")    # 3       ← 정수 나눗셈
print(f"{a} %  {b} = {a % b}")     # 1
print(f"{a} ** {b} = {a ** b}")    # 49      ← 거듭제곱

# 음수의 // 는 내림(floor) — C와 다름
print(f"-7 // 2 = {-7 // 2}")      # -4 (C는 -3)
print(f"-7 %  2 = {-7 % 2}")       # 1  (C는 -1)


print()
print("=" * 50)
print("2. 비교 연산자 + 체이닝")
print("=" * 50)

x = 5
print(f"x = {x}")
print(f"1 < x       → {1 < x}")
print(f"1 < x < 10  → {1 < x < 10}")    # 체이닝! 수학 표기와 같음
print(f"3 == x      → {3 == x}")
print(f"3 != x      → {3 != x}")


print()
print("=" * 50)
print("3. 논리 연산자 — and/or/not (단어!)")
print("=" * 50)

print(f"True and False → {True and False}")     # False
print(f"True or  False → {True or False}")      # True
print(f"not True       → {not True}")           # False

# 단축 평가 — 뒤를 평가하지 않음
def expensive():
    print("  💸 expensive() 호출됨")
    return True

print()
print("False and expensive():", end=" ")
result = False and expensive()       # expensive() 평가 안 됨
print(result)

print("True or expensive():", end=" ")
result = True or expensive()         # 마찬가지로 평가 안 됨
print(result)

# 짧고 흔한 패턴: 기본값
name = ""
display = name or "익명"             # name이 falsy면 "익명"
print(f"display = '{display}'")


print()
print("=" * 50)
print("4. 비트 연산자")
print("=" * 50)

a, b = 0b1100, 0b1010   # 12, 10
print(f"{bin(a)} & {bin(b)} = {bin(a & b)}")   # AND
print(f"{bin(a)} | {bin(b)} = {bin(a | b)}")   # OR
print(f"{bin(a)} ^ {bin(b)} = {bin(a ^ b)}")   # XOR
print(f"~{bin(a)} = {bin(~a)}")                 # NOT
print(f"{bin(a)} << 2 = {bin(a << 2)}")         # 좌 시프트
print(f"{bin(a)} >> 1 = {bin(a >> 1)}")         # 우 시프트


print()
print("=" * 50)
print("5. 할당 연산자 — ++/-- 없음")
print("=" * 50)

x = 10
x += 1                  # ✅ x = x + 1
print(f"x += 1 → {x}")
x -= 2
print(f"x -= 2 → {x}")
x *= 3
print(f"x *= 3 → {x}")

# x++  ← ❌ SyntaxError (C/Java/C# 사용자가 가장 자주 실수)


print()
print("=" * 50)
print("6. 멤버십 / 동일성 (in / is)")
print("=" * 50)

print(f"3 in [1, 2, 3]    → {3 in [1, 2, 3]}")
print(f"5 in [1, 2, 3]    → {5 in [1, 2, 3]}")
print(f"'py' in 'python'  → {'py' in 'python'}")
print(f"'py' in 'snake'   → {'py' in 'snake'}")

# is = 같은 객체인가 (포인터 비교)
a = [1, 2, 3]
b = [1, 2, 3]
print(f"a == b (값 같음)  → {a == b}")
print(f"a is b (같은 객체) → {a is b}")
