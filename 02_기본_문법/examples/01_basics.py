# 들여쓰기 + 변수 + 동적 타이핑 실습
# 실행: python 01_basics.py

print("=" * 50)
print("1. 들여쓰기로 블록 표현")
print("=" * 50)

if True:
print("  안에 있음 (들여쓰기 됨)")
print("  같은 블록")
print("오도경 테스트")
else :
    print("안에 없음")
print("바깥 (들여쓰기 풀림)")

# 중첩 블록 — 들여쓰기 깊이로 계층 표현
if True:
    print("바깥 if")
    if True:
        print("  안쪽 if")
        if True:
            print("    더 안쪽")


print()
print("=" * 50)
print("2. 변수 = 라벨")
print("=" * 50)

x = 42                  # x 라벨이 정수 객체 42를 가리킴
print(f"x = {x}, type = {type(x).__name__}")

x = "hello"             # x 라벨이 새 객체로 옮겨붙음 (C/C++/C#이면 에러)
print(f"x = {x}, type = {type(x).__name__}")

x = [1, 2, 3]           # 리스트 객체로
print(f"x = {x}, type = {type(x).__name__}")

x = print               # 함수 객체도 변수에 들어감
x("⚡ 함수가 변수처럼 호출됨")  # x("...") = print("...")


print()
print("=" * 50)
print("3. 다중 할당 / 값 교환")
print("=" * 50)

a, b, c = 1, 2, 3
print(f"a={a}, b={b}, c={c}")

# 값 교환 — 임시 변수 불필요 (튜플 언패킹)
a, b = b, a
print(f"교환 후: a={a}, b={b}")

# 한 값을 여러 변수에
x = y = z = 0
print(f"x={x}, y={y}, z={z}")


print()
print("=" * 50)
print("4. 같은 객체인지 확인 (is vs ==)")
print("=" * 50)

a = [1, 2, 3]
b = [1, 2, 3]           # 값은 같지만 다른 리스트 객체
c = a                   # c는 a와 같은 객체를 가리킴

print(f"a == b → {a == b}")    # True (값 비교)
print(f"a is b → {a is b}")    # False (다른 객체)
print(f"a is c → {a is c}")    # True  (같은 객체)
print(f"id(a) = {id(a)}")
print(f"id(b) = {id(b)}")
print(f"id(c) = {id(c)}")
# id()는 객체의 고유 식별자 (CPython에선 메모리 주소)
