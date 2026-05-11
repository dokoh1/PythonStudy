# while, break, continue — do-while 흉내, walrus 활용
# 실행: python 03_while.py

print("=" * 50)
print("1. 기본 while")
print("=" * 50)

count = 0
while count < 5:
    print(f"  count = {count}")
    count += 1                      # ++ 없음을 다시 한 번


print()
print("=" * 50)
print("2. break / continue")
print("=" * 50)

n = 0
while n < 10:
    n += 1
    if n == 3:
        print(f"  {n}: continue (3 건너뜀)")
        continue
    if n == 7:
        print(f"  {n}: break (7에서 종료)")
        break
    print(f"  n = {n}")


print()
print("=" * 50)
print("3. do-while 흉내 — while True + break")
print("=" * 50)

# C: do { ... } while (cond);
# Python엔 do-while 없음. 관용구:
import random
attempts = 0
while True:
    attempts += 1
    dice = random.randint(1, 6)
    print(f"  시도 {attempts}: 주사위 = {dice}")
    if dice == 6:
        print(f"  6 나옴 — 종료 ({attempts}번 시도)")
        break


print()
print("=" * 50)
print("4. Walrus 패턴 — 한 줄에 읽기+검사+사용")
print("=" * 50)

# C: while ((line = readline()) != NULL) { ... }
# 시뮬레이션: 미리 만든 입력 리스트
inputs = ["hello", "world", "python", "", "ignored"]
idx = 0

def fake_input():
    global idx
    if idx < len(inputs):
        v = inputs[idx]
        idx += 1
        return v
    return ""

# walrus 없으면
while True:
    line = fake_input()
    if line == "":
        break
    print(f"  옛날: {line}")

# walrus 사용
idx = 0   # 다시 시작
while (line := fake_input()) != "":
    print(f"  walrus: {line}")


print()
print("=" * 50)
print("5. 카운터 + 조건 종합")
print("=" * 50)

# 1부터 누적해서 100을 넘는 첫 합 찾기
total, n = 0, 0
while total <= 100:
    n += 1
    total += n
print(f"  1부터 {n}까지 합 = {total} (처음으로 100 초과)")
