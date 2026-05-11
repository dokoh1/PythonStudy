# f-string 종합 — 포맷 사양 마스터
# 실행: python 01_fstring.py

print("=" * 50)
print("1. 기본 변수 치환")
print("=" * 50)

name = "Claude"
age = 5
print(f"이름: {name}, 나이: {age}")
print(f"내년에는 {age + 1}살")
print(f"이름의 길이: {len(name)}")


print()
print("=" * 50)
print("2. 표현식도 가능")
print("=" * 50)

print(f"제곱: {2 ** 10}")
print(f"대문자: {name.upper()}")
print(f"삼항: {'성인' if age >= 18 else '미성년'}")
print(f"리스트: {[x*x for x in range(4)]}")


print()
print("=" * 50)
print("3. 디버깅용 = (3.8+)")
print("=" * 50)

x = 42
print(f"{x=}")                      # x=42
print(f"{x*2=}")                    # x*2=84
print(f"{name=}")                   # name='Claude'
print(f"{name.upper()=}")           # name.upper()='CLAUDE'

# 디버그 출력 시 매우 유용 — 변수명 일일이 적을 필요 없음


print()
print("=" * 50)
print("4. 실수 포맷")
print("=" * 50)

n = 1234.5678

print(f"|{n:.2f}|")          # |1234.57|       소수점 2자리
print(f"|{n:.0f}|")          # |1235|          반올림
print(f"|{n:10.2f}|")        # |   1234.57|    너비 10
print(f"|{n:<10.2f}|")       # |1234.57   |    좌측
print(f"|{n:^10.2f}|")       # | 1234.57  |    가운데
print(f"|{n:>10.2f}|")       # |   1234.57|    우측
print(f"|{n:010.2f}|")       # |0001234.57|    0 패딩
print(f"|{n:,.2f}|")         # |1,234.57|      천 단위 콤마
print(f"|{n:e}|")            # |1.234568e+03|  과학 표기
print(f"|{n:.3e}|")          # |1.235e+03|     과학 표기 + 정밀도


print()
print("=" * 50)
print("5. 정수 포맷 — 진법")
print("=" * 50)

n = 255

print(f"|{n:b}|")            # 11111111   2진수
print(f"|{n:o}|")            # 377        8진수
print(f"|{n:x}|")            # ff         16진수
print(f"|{n:X}|")            # FF
print(f"|{n:#x}|")           # 0xff       prefix
print(f"|{n:#X}|")           # 0XFF
print(f"|{n:08b}|")          # 11111111   8자리 0 패딩
print(f"|{n:_b}|")           # 1111_1111  4자리마다 _
print(f"|{n:,}|")            # 255 (천 단위 콤마 — 작아서 효과 X)
print(f"|{1234567:,}|")      # 1,234,567


print()
print("=" * 50)
print("6. 문자열 정렬 + 채움 문자")
print("=" * 50)

s = "hi"

print(f"|{s:10}|")           # |hi        |    좌측 (str 기본)
print(f"|{s:>10}|")          # |        hi|    우측
print(f"|{s:^10}|")          # |    hi    |    가운데
print(f"|{s:*^10}|")         # |****hi****|    채움 *
print(f"|{s:->10}|")         # |--------hi|    채움 -
print(f"|{s:0<10}|")         # |hi00000000|    채움 0


print()
print("=" * 50)
print("7. 변환 지정자 (!r !s !a)")
print("=" * 50)

s = "hello\n"
print(f"!s : {s!s}")          # str() — 기본 (실제 줄바꿈됨)
print(f"!r : {s!r}")          # repr() — 'hello\n' 따옴표 포함
print(f"!a : {s!a}")          # ascii() — 비ASCII 이스케이프

# 디버그 시 !r 매우 유용
data = ["hello", "  world  ", "\n"]
for d in data:
    print(f"  {d!r}")          # 따옴표 + 공백·줄바꿈 보임


print()
print("=" * 50)
print("8. 동적 너비/정밀도")
print("=" * 50)

# 너비/정밀도를 변수로
width = 12
precision = 3
n = 3.14159265

print(f"|{n:{width}.{precision}f}|")     # |       3.142|


print()
print("=" * 50)
print("9. 멀티라인 f-string — 표 만들기")
print("=" * 50)

people = [("Alice", 30, "엔지니어"), ("Bob", 25, "디자이너"), ("Charlie", 35, "PM")]

# 헤더
print(f"{'이름':<10} {'나이':>4} {'직업':<10}")
print("-" * 26)

for name, age, job in people:
    print(f"{name:<10} {age:>4} {job:<10}")


print()
print("=" * 50)
print("10. 실전 — 진행률 출력")
print("=" * 50)

import time
total = 20
for i in range(total + 1):
    pct = i / total
    bar_len = 30
    filled = int(bar_len * pct)
    bar = "█" * filled + "·" * (bar_len - filled)
    print(f"\r  [{bar}] {pct*100:5.1f}% ({i:2d}/{total})", end="", flush=True)
    time.sleep(0.03)
print()  # 줄바꿈
