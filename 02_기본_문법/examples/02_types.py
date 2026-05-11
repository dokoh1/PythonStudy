# 기본 자료형 5형제의 특이점 실습
# 실행: python 02_types.py

print("=" * 50)
print("1. int — 임의 정밀도 (오버플로 없음)")
print("=" * 50)

print(f"2 ** 10  = {2 ** 10}")     # 1024
print(f"2 ** 100 = {2 ** 100}")    # C의 long long으론 절대 못 담는 크기
huge = 10 ** 50
print(f"10**50   = {huge}")
print(f"huge * 2 = {huge * 2}")     # 그래도 됨

# C의 비교: int32 최대 = 2147483647 (2 ** 31 - 1)
# C++에서 int32에 2^32 넣으려고 하면 오버플로
# Python은 int 하나로 모든 크기 커버


print()
print("=" * 50)
print("2. float — 부동소수점의 함정")
print("=" * 50)

print(f"0.1 + 0.2 = {0.1 + 0.2}")               # 0.30000000000000004
print(f"0.1 + 0.2 == 0.3 → {0.1 + 0.2 == 0.3}")  # False !!
print()
print("→ 이건 Python 버그 아님. IEEE 754 부동소수점의 본질.")
print("→ C/C++/C# 모두 같은 결과. 실수 비교는 절대값 차이로:")
diff = abs((0.1 + 0.2) - 0.3)
print(f"   abs(diff) = {diff}, 0.001보다 작으면 같다고 봄: {diff < 0.001}")


print()
print("=" * 50)
print("3. bool — 사실은 int의 자식")
print("=" * 50)

print(f"True == 1  → {True == 1}")          # True
print(f"False == 0 → {False == 0}")         # True
print(f"True + True = {True + True}")        # 2 — 진짜로 더해짐
print(f"isinstance(True, int) → {isinstance(True, int)}")  # True (상속관계)


print()
print("=" * 50)
print("4. str — 불변(immutable)")
print("=" * 50)

s = "hello"
print(f"원본: {s}")
print(f"s[0]: {s[0]}")        # 'h' — 인덱싱은 됨

try:
    s[0] = "H"                # 수정 시도
except TypeError as e:
    print(f"수정 시도 → TypeError: {e}")

# 새 문자열로 만드는 건 가능
s = "Hello" + s[1:]            # 슬라이싱은 챕터 4
print(f"새로 만든 결과: {s}")


print()
print("=" * 50)
print("5. None — 시스템에 단 하나뿐 (싱글톤)")
print("=" * 50)

a = [1, 2, 3]
b = [1, 2, 3]
print(f"a is b → {a is b}")    # True — 같은 None 객체

# None은 함수가 명시적 return이 없을 때의 기본 반환값
def no_return():
    pass    # 아무것도 안 함

result = no_return()
print(f"no_return()의 반환 = {result}")
print(f"type = {type(result).__name__}")
