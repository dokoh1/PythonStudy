# 정규식 — re 모듈 기초
# 실행: python 05_regex.py

import re

print("=" * 50)
print("1. 4가지 핵심 함수")
print("=" * 50)

text = "전화번호: 010-1234-5678, 회사: 02-987-6543"

# (1) findall — 모든 매치
nums = re.findall(r"\d+", text)
print(f"findall(\\d+) : {nums}")

# (2) search — 첫 매치
m = re.search(r"\d+", text)
if m:
    print(f"search 첫 매치: '{m.group()}' at {m.start()}~{m.end()}")

# (3) match — 문자열 시작에서만
m = re.match(r"\d+", text)
print(f"match : {m}    (첫 글자가 숫자 아니므로 None)")

m = re.match(r"\D+", text)
print(f"match : '{m.group()}'    (첫 매치)")

# (4) sub — 치환
masked = re.sub(r"\d", "*", text)
print(f"sub : {masked}")


print()
print("=" * 50)
print("2. 자주 쓰는 패턴")
print("=" * 50)

samples = [
    (r"\d+",        "abc123def456"),
    (r"\D+",        "abc123def456"),
    (r"\w+",        "hello, world! foo_bar"),
    (r"\s+",        "hello   world\tfoo"),
    (r"^\w+",       "hello world"),                # 시작
    (r"\w+$",       "hello world"),                # 끝
    (r".",          "a\nb"),                        # . 은 \n 제외
    (r"[aeiou]",    "Hello, World"),                # 문자 클래스
    (r"[^aeiou]",   "Hello"),                       # 부정
    (r"\d{3}",      "12345"),                       # 정확히 3개
    (r"\d{2,4}",    "12345"),                       # 2~4개
    (r"a*",         "aaab"),                        # 0회 이상
    (r"a+",         "aaab"),                        # 1회 이상
    (r"a?",         "abab"),                        # 0 또는 1
]

for pat, s in samples:
    matches = re.findall(pat, s)
    print(f"  {pat!r:<15} on {s!r:<25} → {matches}")


print()
print("=" * 50)
print("3. 그룹 캡처 — ( )")
print("=" * 50)

text = "회사 메일: bob@example.com, 개인 메일: alice@gmail.com"

# 전체 매치 + 그룹
for m in re.finditer(r"(\w+)@(\w+\.\w+)", text):
    print(f"  full   : {m.group(0)}")
    print(f"  user   : {m.group(1)}")
    print(f"  domain : {m.group(2)}")
    print(f"  groups : {m.groups()}")
    print()

# findall + 그룹 → 튜플 리스트
results = re.findall(r"(\w+)@(\w+\.\w+)", text)
print(f"findall : {results}")


print()
print("=" * 50)
print("4. 명명된 그룹 — (?P<name>...)")
print("=" * 50)

m = re.search(r"(?P<user>\w+)@(?P<domain>\w+\.\w+)", "ping bob@example.com")
if m:
    print(f"user   : {m.group('user')}")
    print(f"domain : {m.group('domain')}")
    print(f"dict   : {m.groupdict()}")


print()
print("=" * 50)
print("5. sub — 치환 + 그룹 참조")
print("=" * 50)

# 이름 형식 바꾸기 — 'Lastname, Firstname' → 'Firstname Lastname'
text = "Doe, John\nSmith, Jane"
result = re.sub(r"(\w+), (\w+)", r"\2 \1", text)
print(result)

# 명명된 그룹으로 치환
result = re.sub(r"(?P<last>\w+), (?P<first>\w+)",
                r"\g<first> \g<last>",
                text)
print(result)

# 함수로 동적 치환
def upper_match(m):
    return m.group().upper()

result = re.sub(r"\bhello\b", upper_match, "say hello to hello world")
print(f"\n함수 치환: {result}")


print()
print("=" * 50)
print("6. 컴파일 — 같은 패턴 반복 사용")
print("=" * 50)

email_re = re.compile(r"\b[\w.]+@[\w.]+\b")

texts = [
    "ping bob@example.com",
    "또는 alice@gmail.com 으로",
    "no email here",
]

for t in texts:
    matches = email_re.findall(t)
    print(f"  {t!r:<35} → {matches}")


print()
print("=" * 50)
print("7. 플래그 — 대소문자 무시 등")
print("=" * 50)

text = "Hello HELLO hello hElLo"

# 기본
print(f"대소 구분    : {re.findall(r'hello', text)}")

# 무시
print(f"IGNORECASE   : {re.findall(r'hello', text, re.IGNORECASE)}")

# DOTALL — . 이 줄바꿈도 매치
multiline = "line1\nline2"
print(f". (기본)     : {re.findall(r'.+', multiline)}")
print(f"DOTALL       : {re.findall(r'.+', multiline, re.DOTALL)}")


print()
print("=" * 50)
print("8. 실전 — 한국 전화번호 + 이메일 추출")
print("=" * 50)

text = """
연락처:
  - 010-1234-5678
  - 02-987-6543
  - bob@example.com
  - alice@gmail.com
  - 회사 ext. 1234
"""

phones = re.findall(r"\d{2,3}-\d{3,4}-\d{4}", text)
emails = re.findall(r"\b[\w.]+@[\w.]+\b", text)

print(f"전화번호 : {phones}")
print(f"이메일   : {emails}")


print()
print("=" * 50)
print("9. ⚠️ 흔한 실수 — greedy vs lazy")
print("=" * 50)

text = "<b>bold</b> and <i>italic</i>"

# greedy (기본) — 가능한 한 많이
print(f"greedy <.*>  : {re.findall(r'<.*>', text)}")
# lazy — 가능한 한 적게 (?를 +나 * 뒤에)
print(f"lazy   <.*?> : {re.findall(r'<.*?>', text)}")
