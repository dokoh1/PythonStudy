# 슬라이싱 마스터 — Python의 가장 강력한 인덱싱 문법
# [start:stop:step]
# 실행: python 02_slicing.py

print("=" * 50)
print("1. 기본 슬라이싱 [start:stop]")
print("=" * 50)

s = list(range(10))             # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"s         = {s}")
print(f"s[2:5]    = {s[2:5]}")     # [2, 3, 4]   — 5는 미포함!
print(f"s[:3]     = {s[:3]}")      # [0, 1, 2]
print(f"s[7:]     = {s[7:]}")      # [7, 8, 9]
print(f"s[:]      = {s[:]}")       # 전체 (복사본!)

# 인덱스가 범위 벗어나도 에러 안 남 — 알아서 잘림
print(f"s[100:]   = {s[100:]}")    # []
print(f"s[:100]   = {s[:100]}")    # 전체


print()
print("=" * 50)
print("2. 음수 인덱스")
print("=" * 50)

print(f"s[-1]     = {s[-1]}")       # 9
print(f"s[-3:]    = {s[-3:]}")      # [7, 8, 9]  마지막 3개
print(f"s[:-2]    = {s[:-2]}")      # [0..7]     마지막 2개 제외
print(f"s[-5:-2]  = {s[-5:-2]}")    # [5, 6, 7]


print()
print("=" * 50)
print("3. step — [start:stop:step]")
print("=" * 50)

print(f"s[::2]    = {s[::2]}")      # [0, 2, 4, 6, 8]   짝수 인덱스
print(f"s[1::2]   = {s[1::2]}")     # [1, 3, 5, 7, 9]   홀수 인덱스
print(f"s[::3]    = {s[::3]}")      # [0, 3, 6, 9]
print(f"s[1:8:2]  = {s[1:8:2]}")    # [1, 3, 5, 7]


print()
print("=" * 50)
print("4. ⭐ 음수 step — 뒤집기 관용구")
print("=" * 50)

print(f"s[::-1]   = {s[::-1]}")     # [9, 8, ... 0] — 전체 뒤집기
print(f"s[::-2]   = {s[::-2]}")     # [9, 7, 5, 3, 1]
print(f"s[7:2:-1] = {s[7:2:-1]}")   # [7, 6, 5, 4, 3]


print()
print("=" * 50)
print("5. 문자열 슬라이싱 — 동일하게 동작")
print("=" * 50)

text = "Hello, World!"
print(f"text         = {text!r}")
print(f"text[7:12]   = {text[7:12]!r}")     # 'World'
print(f"text[:5]     = {text[:5]!r}")       # 'Hello'
print(f"text[::-1]   = {text[::-1]!r}")     # '!dlroW ,olleH'  뒤집기

# 회문 검사
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

print(f"is_palindrome('level') = {is_palindrome('level')}")
print(f"is_palindrome('hello') = {is_palindrome('hello')}")


print()
print("=" * 50)
print("6. 슬라이스에 대입 — 부분 교체")
print("=" * 50)

a = [1, 2, 3, 4, 5]
print(f"원본            = {a}")

a[1:3] = [99, 99, 99]                # 길이 달라도 OK (in-place)
print(f"a[1:3] = [99,99,99] → {a}")  # [1, 99, 99, 99, 4, 5]

a[1:4] = []                           # 부분 삭제
print(f"a[1:4] = []        → {a}")

# step 슬라이스에 대입은 길이 일치해야
b = [0, 0, 0, 0, 0]
b[::2] = [1, 2, 3]                    # 인덱스 0, 2, 4
print(f"b[::2] = [1,2,3]   → {b}")    # [1, 0, 2, 0, 3]


print()
print("=" * 50)
print("7. 슬라이스로 복사")
print("=" * 50)

original = [1, 2, 3]
copy_via_slice = original[:]          # 가장 짧은 복사 관용구
copy_via_slice.append(99)
print(f"original        = {original}")     # 변하지 않음
print(f"copy_via_slice  = {copy_via_slice}")
