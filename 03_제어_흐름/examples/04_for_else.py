# for-else / while-else — 파이썬 특이 기능
# break 없이 루프가 끝났을 때 else 블록 실행
# 실행: python 04_for_else.py

print("=" * 50)
print("1. for-else 기본 동작")
print("=" * 50)

print("[break 일어남 — else 안 실행]")
for n in range(10):
    if n == 5:
        print(f"  {n}: break!")
        break
    print(f"  n = {n}")
else:
    print("  (else) 정상 종료 — 이 줄은 안 나옴")

print()
print("[break 안 일어남 — else 실행]")
for n in range(3):
    print(f"  n = {n}")
else:
    print("  (else) 정상 종료 — 이 줄이 나옴")


print()
print("=" * 50)
print("2. 진짜 활용 — 검색 패턴")
print("=" * 50)

def find_target(items, target):
    for i, item in enumerate(items):
        if item == target:
            print(f"  '{target}' 찾음 — 인덱스 {i}")
            return i
    else:
        print(f"  '{target}' 없음")
        return -1

items = ["apple", "banana", "cherry"]
find_target(items, "banana")
find_target(items, "durian")

# 더 흔한 형태: 플래그 변수 없이 깔끔
def has_negative(numbers):
    for n in numbers:
        if n < 0:
            print(f"  음수 발견: {n}")
            break
    else:
        print("  음수 없음 — 모두 양수/0")

print()
has_negative([1, 2, 3, -1, 5])
has_negative([1, 2, 3, 4])


print()
print("=" * 50)
print("3. while-else — 같은 원리")
print("=" * 50)

# 비밀번호 시도 흉내 (자동화 — 미리 정한 입력)
correct = "secret"
attempts = ["wrong1", "wrong2", "secret", "extra"]   # 3번째에 맞음
i = 0

print("[성공 케이스]")
while i < len(attempts):
    if attempts[i] == correct:
        print(f"  {i+1}번째 시도: 성공!")
        break
    print(f"  {i+1}번째 시도: 실패")
    i += 1
else:
    print("  (else) 모두 실패 — 차단")
# break 일어났으니 else 미실행

print()
print("[실패 케이스 — 다 틀림]")
attempts2 = ["w1", "w2", "w3"]
i = 0
while i < len(attempts2):
    if attempts2[i] == correct:
        print(f"  성공!")
        break
    print(f"  {i+1}번째 시도: 실패")
    i += 1
else:
    print("  (else) 모두 실패 — 차단")


print()
print("=" * 50)
print("4. 소수 찾기 — for-else의 고전 예시")
print("=" * 50)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False           # 약수 발견 → 소수 아님
    else:
        return True                # for가 break 없이 끝남 → 약수 없었음

for n in range(2, 20):
    print(f"  {n}: {'소수' if is_prime(n) else '합성수'}")
