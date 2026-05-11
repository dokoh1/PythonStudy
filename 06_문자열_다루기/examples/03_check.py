# 검사 메서드 — is*, startswith, endswith, in
# 실행: python 03_check.py

print("=" * 50)
print("1. is* 메서드 — 문자 구성 검사")
print("=" * 50)

samples = ["123", "abc", "abc123", "Hello", "  ", "", "123.45", "한글", "ABC"]

print(f"{'문자열':<10} isdigit isalpha isalnum isspace isupper")
print("-" * 50)
for s in samples:
    print(f"{s!r:<10} "
          f"{str(s.isdigit()):<7} "
          f"{str(s.isalpha()):<7} "
          f"{str(s.isalnum()):<7} "
          f"{str(s.isspace()):<7} "
          f"{str(s.isupper()):<7}")

# ⚠ 빈 문자열은 모든 is* 가 False (논리적으로)
# ⚠ "123.45".isdigit() == False  (점이 있어서)
# ⚠ "한글".isalpha() == True     (유니코드라 한글도 알파)


print()
print("=" * 50)
print("2. startswith / endswith")
print("=" * 50)

filename = "report_2026.pdf"

print(f"startswith('report') = {filename.startswith('report')}")
print(f"endswith('.pdf')     = {filename.endswith('.pdf')}")

# 튜플로 여러 개 한 번에 체크
print(f"endswith(('.pdf', '.docx')) = {filename.endswith(('.pdf', '.docx'))}")

# 시작 위치 지정
url = "https://example.com"
print(f"startswith('example', 8) = {url.startswith('example', 8)}")  # 인덱스 8부터


print()
print("=" * 50)
print("3. in / not in")
print("=" * 50)

s = "Hello, World!"
print(f"'World' in s     = {'World' in s}")
print(f"'world' in s     = {'world' in s}")          # 대소문자 구분
print(f"'world' in s.lower() = {'world' in s.lower()}")

# 한글
text = "오늘은 화요일입니다"
print(f"'화요일' in text = {'화요일' in text}")


print()
print("=" * 50)
print("4. 실전 — 입력 검증")
print("=" * 50)

def validate_email(email):
    """아주 단순한 이메일 형식 검사."""
    if not email:
        return False, "비어 있음"
    if "@" not in email:
        return False, "@ 없음"
    if email.count("@") > 1:
        return False, "@ 여러 개"
    user, domain = email.split("@")
    if not user or not domain:
        return False, "user 또는 domain 비어 있음"
    if "." not in domain:
        return False, "domain에 . 없음"
    return True, "OK"

emails = ["bob@example.com", "no_at_sign", "a@b@c", "@nodomain.com",
          "nouser@", "weird@nodot", "valid@a.b"]

for e in emails:
    ok, msg = validate_email(e)
    mark = "✅" if ok else "❌"
    print(f"  {mark} {e:<25} {msg}")


print()
print("=" * 50)
print("5. 정수 변환 가능한지 안전하게 검사")
print("=" * 50)

candidates = ["42", "-7", "3.14", "abc", "  10  ", "", "42abc"]

for s in candidates:
    try:
        n = int(s)
        print(f"  '{s}' → int OK: {n}")
    except ValueError:
        # isdigit은 음수/공백/소수 다 못 잡음
        print(f"  '{s}' → 변환 실패 (isdigit: {s.isdigit()})")


print()
print("=" * 50)
print("6. 문자열 비교 — == 와 ord")
print("=" * 50)

print(f"'abc' == 'abc'  : {'abc' == 'abc'}")
print(f"'abc' == 'ABC'  : {'abc' == 'ABC'}")
print(f"'abc' < 'abd'   : {'abc' < 'abd'}")          # 사전순 비교
print(f"'abc' < 'abcd'  : {'abc' < 'abcd'}")         # 짧은 게 앞

# 한 글자 → 코드포인트
print(f"ord('a')  = {ord('a')}")               # 97
print(f"ord('가') = {ord('가')}")
print(f"chr(97)   = '{chr(97)}'")
print(f"chr(0xAC00) = '{chr(0xAC00)}'")        # 한글 '가'
