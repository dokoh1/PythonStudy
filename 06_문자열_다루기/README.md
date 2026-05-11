# 06. 문자열 다루기

## 🎯 이 챕터에서 배우는 것
- 문자열 리터럴의 다양한 형태 (`'`, `"`, `"""`, `r""`, `f""`)
- ⭐ **f-string** — 포맷 사양 자세히 (정렬, 너비, 정밀도)
- 옛날 포맷 방식 (`%`, `.format`) — 보긴 봐야 함
- 주요 메서드 카탈로그 — `split`/`join`/`strip`/`replace`/`find`
- 검사 메서드 — `startswith`, `isdigit` 등
- 인코딩: `str` ↔ `bytes` (`encode`/`decode`)
- 정규식 (`re`) 기초

---

## 1. 문자열 리터럴 — 5가지 형태

```python
a = 'hello'           # 작은따옴표
b = "hello"           # 큰따옴표 (둘 다 동등)
c = """여러 줄
       문자열"""        # 트리플 — 줄바꿈 그대로
d = r"C:\new\file"    # raw — \ 이스케이프 안 함 (정규식·경로에 유용)
e = f"x = {x}"        # f-string — 변수 치환
```

> **C와 차이**: C/C++의 `'a'` 는 char (1 byte). Python엔 char 타입 없음. `'a'` 는 길이 1인 str.

### Raw string의 위력
```python
# 일반
path = "C:\\new\\file"          # 백슬래시 두 번
regex = "\\d+\\s+\\w+"          # 정규식이 \\ 범벅

# raw — 훨씬 깔끔
path = r"C:\new\file"
regex = r"\d+\s+\w+"
```

> ⚠️ raw string은 **`\` 로 끝날 수 없음**. `r"C:\"` ❌. `r"C:" "\\"` 같은 우회 필요.

### 멀티라인 트릭
```python
sql = """
SELECT *
FROM users
WHERE id = 1
"""

# 여러 줄을 하나로 — 인접 리터럴 자동 연결
long = (
    "이 문장은 "
    "여러 줄로 나뉘었지만 "
    "결국 하나의 문자열이 된다."
)
```

---

## 2. ⭐ f-string — 모든 포맷의 핵심 (3.6+)

### 기본
```python
name = "Claude"
age = 5
print(f"이름: {name}, 나이: {age}")
```

C# `$"..."` 와 거의 동일.

### 표현식 OK
```python
print(f"{2 ** 10}")              # 1024
print(f"{name.upper()}")         # CLAUDE
print(f"{'길어' if age > 1 else '짧아'}")
print(f"리스트: {[x*x for x in range(3)]}")
```

### 디버깅용 `=` (3.8+)
```python
x = 42
print(f"{x=}")                   # x=42  ← 변수 이름까지 자동
print(f"{x*2=}")                 # x*2=84
```

### 포맷 사양 — `{값:사양}`

```python
n = 1234.5678

print(f"{n:.2f}")        # 1234.57           — 소수점 2자리
print(f"{n:.0f}")        # 1235              — 반올림
print(f"{n:10.2f}")      # '   1234.57'      — 너비 10, 우측 정렬 (기본)
print(f"{n:<10.2f}")     # '1234.57   '      — 좌측 정렬
print(f"{n:^10.2f}")     # ' 1234.57  '      — 가운데
print(f"{n:>10.2f}")     # '   1234.57'      — 우측 (기본)
print(f"{n:010.2f}")     # '0001234.57'      — 0 패딩
print(f"{n:,.2f}")       # 1,234.57          — 천 단위 콤마
print(f"{n:e}")          # 1.234568e+03      — 과학 표기
print(f"{n:%}")          # 123456.780000%    — 퍼센트
```

### 정수 포맷
```python
n = 255
print(f"{n:b}")          # 11111111       — 2진수
print(f"{n:o}")          # 377            — 8진수
print(f"{n:x}")          # ff             — 16진수
print(f"{n:X}")          # FF
print(f"{n:#x}")         # 0xff           — prefix
print(f"{n:08b}")        # 11111111       — 0 패딩
```

### 문자열 정렬
```python
s = "hi"
print(f"|{s:10}|")       # |hi        |   — 좌측 (str 기본)
print(f"|{s:>10}|")      # |        hi|
print(f"|{s:^10}|")      # |    hi    |
print(f"|{s:*^10}|")     # |****hi****|   — 채움 문자 '*'
```

### `!r`, `!s`, `!a` — 변환 지정자
```python
s = "hello\n"
print(f"{s}")            # hello (실제 줄바꿈됨)
print(f"{s!r}")          # 'hello\n'  — repr() 결과 (디버깅에 유용)
print(f"{s!s}")          # str() (기본)
print(f"{s!a}")          # ascii() — 비ASCII는 \u 이스케이프
```

> **자주 쓰는 패턴**: 디버그 출력 시 `f"{var!r}"` 로 따옴표·이스케이프까지 보이게.

---

## 3. 다른 포맷 방식 — 보기는 봐야 함

### `.format()` (3.0+)
```python
"이름: {}, 나이: {}".format("Claude", 5)
"이름: {0}, 나이: {1}, {0}".format("Claude", 5)        # 인덱스
"이름: {name}, 나이: {age}".format(name="Claude", age=5)
"{:.2f}".format(3.14159)
```

### `%` 포맷 (옛날 C 스타일)
```python
"이름: %s, 나이: %d" % ("Claude", 5)
"%.2f" % 3.14159
"%(name)s = %(age)d" % {"name": "Claude", "age": 5}
```

> 💡 **신규 코드는 무조건 f-string.** `.format`/`%` 는 옛날 코드 읽을 때만 알면 됨.

---

## 4. 주요 메서드 — 카탈로그

### 변환 (새 문자열 반환 — str은 불변)
```python
s = "  Hello, World!  "

s.upper()                # '  HELLO, WORLD!  '
s.lower()                # '  hello, world!  '
s.title()                # '  Hello, World!  '
s.capitalize()           # '  hello, world!  '
s.swapcase()             # '  hELLO, wORLD!  '

s.strip()                # 'Hello, World!'        — 양 끝 공백 제거
s.lstrip()               # 'Hello, World!  '
s.rstrip()               # '  Hello, World!'
s.strip(",.! ")          # 'Hello, World'          — 특정 문자 제거

s.replace(",", " /")     # '  Hello / World!  '
s.replace("l", "L", 2)   # 처음 2개만 교체
```

### 분할 / 결합
```python
csv = "apple,banana,cherry"
csv.split(",")           # ['apple', 'banana', 'cherry']
csv.split(",", 1)        # ['apple', 'banana,cherry']  — 최대 1번 분할
"hello world".split()    # ['hello', 'world']  — 공백 기준 (연속 공백 무시)

text = "line1\nline2\nline3"
text.splitlines()        # ['line1', 'line2', 'line3']

",".join(["a", "b", "c"])    # 'a,b,c'
" ".join(["hello", "world"]) # 'hello world'
```

> ⚠️ **`join` 의 인자는 문자열 리스트**여야 함. 숫자 리스트면 에러:
> ```python
> ",".join([1, 2, 3])              # ❌ TypeError
> ",".join(str(x) for x in [1,2,3]) # ✅ '1,2,3'
> ```

### 검색
```python
s = "Hello, World!"

s.find("World")          # 7    — 못 찾으면 -1
s.find("xxx")            # -1
s.index("World")         # 7    — 못 찾으면 ValueError
s.rfind("l")             # 10   — 뒤에서 찾기
s.count("l")             # 3
"World" in s             # True — 단순 존재 확인은 in 권장
```

### 검사 — `is*` 메서드
```python
"123".isdigit()          # True
"abc".isalpha()          # True
"abc123".isalnum()       # True
"   ".isspace()          # True
"Hello".istitle()        # True
"HELLO".isupper()        # True
"".isdigit()             # False — 빈 문자열은 모두 False
```

### 시작/끝 검사
```python
"hello.py".startswith("hello")           # True
"hello.py".endswith((".py", ".pyc"))     # True (튜플로 여러 개)
```

---

## 5. 슬라이싱 (챕터 4 복습)

```python
s = "Hello, World!"
s[7:12]          # 'World'
s[::-1]          # '!dlroW ,olleH'  — 뒤집기
s[::2]           # 'Hlo ol!'
```

문자열은 **불변**이라 `s[0] = "h"` ❌. 새 문자열로 만들기:
```python
s = "h" + s[1:]
```

---

## 6. 인코딩 — `str` ↔ `bytes`

파이썬에서:
- **`str`** = 유니코드 텍스트 (사람이 읽는 글자)
- **`bytes`** = 바이트 시퀀스 (네트워크·파일 전송)

```python
text = "안녕"
b = text.encode("utf-8")       # str → bytes
print(b)                        # b'\xec\x95\x88\xeb\x85\x95'

text2 = b.decode("utf-8")      # bytes → str
print(text2)                    # 안녕
```

### 한글 한 글자가 몇 바이트?
```python
len("안녕")                     # 2  (2글자)
len("안녕".encode("utf-8"))    # 6  (6 바이트, 한글 1자 = 3바이트 UTF-8)
```

### 다른 인코딩
```python
"안녕".encode("euc-kr")         # b'\xbe\xc8\xb3\xe7'  (4 바이트)
"안녕".encode("cp949")          # 같음
```

> 💡 챕터 1에서 만났던 PowerShell 콘솔 깨짐도 인코딩 문제. UTF-8과 cp949가 안 맞아서.

### bytes 리터럴
```python
raw = b"hello"                  # ASCII만
raw = b"\xea\xb9\x80"           # 임의 바이트
raw + b" world"                 # 연결
```

---

## 7. 정규식 — `re` 모듈 기초

표준 라이브러리. 임포트만 하면 됨.

```python
import re
```

### 핵심 함수 4개
| 함수 | 역할 |
|---|---|
| `re.search(p, s)` | 첫 매치 찾기 |
| `re.match(p, s)` | **문자열 시작에서만** 매치 |
| `re.findall(p, s)` | 모든 매치 리스트 |
| `re.sub(p, repl, s)` | 매치를 repl로 치환 |

### 예시
```python
import re

# 모든 숫자 추출
nums = re.findall(r"\d+", "전화 010-1234-5678, 코드 42")
# ['010', '1234', '5678', '42']

# 첫 매치
m = re.search(r"\d+", "answer is 42")
if m:
    print(m.group())          # '42'
    print(m.start(), m.end()) # 10, 12

# 치환
re.sub(r"\s+", " ", "hello    world  foo")    # 'hello world foo'

# 그룹 캡처
m = re.search(r"(\w+)@(\w+\.\w+)", "ping me at bob@example.com")
m.group(0)        # 'bob@example.com' (전체)
m.group(1)        # 'bob'
m.group(2)        # 'example.com'
```

### 자주 쓰는 패턴
| 패턴 | 의미 |
|---|---|
| `\d` | 숫자 한 글자 |
| `\D` | 숫자 아닌 한 글자 |
| `\w` | 알파넘+`_` |
| `\W` | `\w`의 반대 |
| `\s` | 공백 |
| `\S` | 공백 아님 |
| `.` | 임의 한 글자 (개행 제외) |
| `^` | 시작 |
| `$` | 끝 |
| `*` | 0회 이상 |
| `+` | 1회 이상 |
| `?` | 0 또는 1회 |
| `{n,m}` | n~m회 |
| `[abc]` | a, b, c 중 하나 |
| `[^abc]` | a, b, c 제외 |
| `(...)` | 그룹 |
| `\|` | 또는 |

### 컴파일 — 같은 패턴 반복 사용 시
```python
pat = re.compile(r"\d+")
for line in lines:
    nums = pat.findall(line)        # 미리 컴파일 → 빠름
```

> 💡 정규식은 강력하지만 어렵다. 처음엔 `\d+`, `\w+`, `\s+`, `.*?` 정도만 알아도 충분. 복잡한 건 [regex101.com](https://regex101.com) 같은 비주얼 도구로.

---

## 8. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| `char` 타입 | ❌ 없음. 1글자도 `str` |
| 문자열 비교 `strcmp` | ❌ 그냥 `==`, `<`, `>` |
| `\0`로 끝남 | ❌ 길이 별도 저장 |
| `s[0] = 'A'` | ❌ str은 불변 |
| `printf("%d", n)` | ❌ `print(f"{n}")` |
| `String.Format` | ❌ f-string 권장 |
| `s.length` | ❌ `len(s)` (속성 아님 함수) |
| `s.contains(x)` | ❌ `x in s` |
| `s.toUpperCase()` | ❌ `s.upper()` (소문자 메서드명) |
| `string == null` | ❌ `s is None` (빈 문자열은 `s == ""`) |

---

## 9. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_fstring.py` | f-string 종합 — 포맷 사양, 정렬, 진법 변환 |
| `02_methods.py` | split/join/strip/replace/find 등 |
| `03_check.py` | is*, startswith/endswith, in |
| `04_encoding.py` | encode/decode, bytes, UTF-8 vs cp949 |
| `05_regex.py` | re 모듈 — search, findall, sub, group |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. f-string에서 변수 이름까지 자동 출력하려면?
2. `f"{n:.2f}"` 의 의미는?
3. `","` 으로 나눈 리스트를 다시 합치려면?
4. `s.find("x")` 가 못 찾았을 때 반환값은? `s.index("x")` 와의 차이는?
5. raw string은 어떨 때 쓰나?
6. `"안녕".encode("utf-8")` 의 길이는?
7. 정규식 `\d+` 의 의미는?
8. f-string에서 디버그용 변수+값 표시 문법은?

---

## 다음 챕터

→ **07. 모듈과 패키지** — `import`, 표준 라이브러리, `pip`, 가상환경 실전
