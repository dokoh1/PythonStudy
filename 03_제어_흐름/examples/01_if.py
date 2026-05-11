# if / elif / else, 삼항, walrus 실습
# 실행: python 01_if.py

print("=" * 50)
print("1. if / elif / else 기본")
print("=" * 50)

x = 10

if x > 0:
    print(f"{x} 는 양수")
elif x < 0:
    print(f"{x} 는 음수")
else:
    print(f"{x} 는 0")

# elif는 한 단어! else if 가 아님


print()
print("=" * 50)
print("2. 중첩 if")
print("=" * 50)

age = 17
has_id = True

if age >= 18:
    print("성인 — 통과")
else:
    if has_id:
        print("미성년자 + ID 있음 — 보호자 동반 시 가능")
    else:
        print("미성년자 + ID 없음 — 통과 불가")


print()
print("=" * 50)
print("3. 삼항 연산자 (조건부 표현식)")
print("=" * 50)

# 일반적인 if-else 한 줄 압축
score = 75
grade = "Pass" if score >= 60 else "Fail"
print(f"점수 {score} → {grade}")

# C의 (cond) ? a : b 와 순서가 다름!
# Python: 값_참 if 조건 else 값_거짓
# C:      조건 ? 값_참 : 값_거짓

# 중첩도 가능 (가독성 떨어지니 자제)
n = 0
sign = "+" 
if n > 0 
else "-" 
if n < 0 
else "0"
print(f"{n} → {sign}")


print()
print("=" * 50)
print("4. Walrus 연산자 := (3.8+)")
print("=" * 50)

# 옛날 방식
import random
value = random.randint(1, 100)
if value > 50:
    print(f"옛날 방식: 큰 수 {value}")

# Walrus — 할당과 조건을 한 줄에
if (value := random.randint(1, 100)) > 50:
    print(f"Walrus: 큰 수 {value}")
else:
    print(f"Walrus: 작은 수 {value}")

# 자주 쓰이는 또 다른 패턴 — 비싼 계산 결과를 조건과 본문에서 모두 쓸 때
data = [1, 2, 3, 4, 5]
if (n := len(data)) > 3:
    print(f"길이 {n}, 처리 가능")
# n 변수가 if 본문에서도 살아있음 (블록 스코프 없음 — 챕터 5)


print()
print("=" * 50)
print("5. 멀티 조건 — and / or")
print("=" * 50)

age = 25
has_license = True

if age >= 18 and has_license:
    print("운전 가능")

# 체이닝 — 수학 표기처럼
temperature = 22
if 18 <= temperature <= 28:
    print(f"적당한 온도: {temperature}°C")

# in 연산자 — 여러 값 중 하나인지 (C에선 || 로 길게)
day = "토"
if day in ("토", "일"):       # C: day == "토" || day == "일"
    print("주말!")
