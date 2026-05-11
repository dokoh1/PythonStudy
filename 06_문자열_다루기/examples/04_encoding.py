# 인코딩 — str ↔ bytes
# 실행: python 04_encoding.py

print("=" * 50)
print("1. str vs bytes")
print("=" * 50)

text = "안녕"
b_utf8 = text.encode("utf-8")
b_cp949 = text.encode("cp949")     # = euc-kr

print(f"text         = {text!r}, type = {type(text).__name__}")
print(f"len(text)    = {len(text)}    (글자 수)")
print()
print(f"UTF-8 bytes  = {b_utf8!r}")
print(f"len(b_utf8)  = {len(b_utf8)}    (한글 1자 = 3바이트 UTF-8)")
print()
print(f"cp949 bytes  = {b_cp949!r}")
print(f"len(b_cp949) = {len(b_cp949)}   (한글 1자 = 2바이트 cp949)")


print()
print("=" * 50)
print("2. encode / decode 왕복")
print("=" * 50)

original = "Hello, 안녕! 🌍"
print(f"원본       : {original}")

encoded = original.encode("utf-8")
print(f"UTF-8      : {encoded}")
print(f"바이트 수   : {len(encoded)}")

decoded = encoded.decode("utf-8")
print(f"디코딩 결과: {decoded}")
print(f"같은가?    : {original == decoded}")


print()
print("=" * 50)
print("3. ⚠️ 잘못된 인코딩 — 깨짐")
print("=" * 50)

text = "안녕"
b_utf8 = text.encode("utf-8")

# UTF-8로 인코딩한 걸 cp949로 디코딩 시도
try:
    wrong = b_utf8.decode("cp949")
    print(f"잘못 디코딩: {wrong!r}    ← 이상한 글자")
except UnicodeDecodeError as e:
    print(f"디코드 에러: {e}")

# errors 옵션 — 깨진 부분 처리
print()
print("[errors 옵션]")
b = b"\xff\xff\xfe hello"
print(f"strict (기본) : ", end="")
try:
    b.decode("utf-8")
except UnicodeDecodeError as e:
    print(f"UnicodeDecodeError")

print(f"replace      : {b.decode('utf-8', errors='replace')!r}")
print(f"ignore       : {b.decode('utf-8', errors='ignore')!r}")


print()
print("=" * 50)
print("4. ASCII만일 때 — encode 단축")
print("=" * 50)

ascii_text = "Hello"
print(f"text  = {ascii_text}")
print(f"bytes = {ascii_text.encode()}")           # 기본 인코딩 = utf-8
print(f"          = {ascii_text.encode('ascii')}")  # 명시
print(f"          = {bytes(ascii_text, 'utf-8')}")  # 생성자


print()
print("=" * 50)
print("5. bytes 다루기 — 인덱싱은 정수 반환")
print("=" * 50)

b = b"hello"
print(f"b      = {b}")
print(f"b[0]   = {b[0]}    (정수! ASCII 코드 'h'=104)")
print(f"chr(b[0]) = '{chr(b[0])}'")
print(f"b[:3]  = {b[:3]}    (슬라이싱은 bytes)")

# 16진수로 보기
b = "안녕".encode("utf-8")
print(f"hex    = {b.hex()}")
print(f"hex(' ') = {b.hex(' ')}")               # 구분자
print(f"hex(' ', 2) = {b.hex(' ', 2)}")          # 2바이트씩


print()
print("=" * 50)
print("6. 실전 — 파일은 보통 utf-8로 읽고 씀")
print("=" * 50)

# 이건 메모리 상에서만
content = "한글 파일 내용\n여러 줄"

# 텍스트 모드 ("r") — str 반환
# 바이너리 모드 ("rb") — bytes 반환
# 챕터 10에서 자세히

# 미리 변환해두면 안전
b = content.encode("utf-8")
print(f"파일에 쓸 바이트: {repr(b)[:40]}...")          # repr 먼저 호출
decoded = b.decode("utf-8")
print(f"읽어서 디코딩: {decoded[:20]}...")


print()
print("=" * 50)
print("7. URL 인코딩 — 인코딩의 사촌")
print("=" * 50)

from urllib.parse import quote, unquote

text = "안녕 hello world!"
encoded = quote(text)
print(f"URL 인코딩 : {encoded}")
print(f"역변환     : {unquote(encoded)}")

# Base64 — 또 다른 인코딩
import base64
data = b"Hello, World!"
encoded = base64.b64encode(data)
print(f"\nBase64    : {encoded}")
print(f"디코딩    : {base64.b64decode(encoded)}")
