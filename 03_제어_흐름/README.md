# 03. 제어 흐름

## 🎯 이 챕터에서 배우는 것
- `if` / `elif` / `else` — 조건 분기
- 삼항 연산자 (`x if cond else y`) 와 walrus (`:=`)
- `for` 루프 — **C와 완전히 다름** (for-each 스타일만 존재)
- `range`, `enumerate`, `zip` — for 루프의 단짝
- `while` 루프, `break` / `continue`
- **`for-else` / `while-else`** — 파이썬 특이 기능
- `match`/`case` — 강력한 패턴 매칭 (3.10+)
- `pass`, `...` (Ellipsis) — placeholder

---

## 1. `if` / `elif` / `else`

```python
x = 10

if x > 0:
    print("양수")
elif x < 0:
    print("음수")
else:
    print("0")
```

### C/C++/C#과의 차이
| | C/C++/C# | **Python** |
|---|---|---|
| 키워드 | `else if` | **`elif`** (한 단어) |
| 괄호 | `if (x > 0) {` | `if x > 0:` (괄호 X, 콜론 O) |
| 블록 | `{ ... }` | 들여쓰기 |

### 삼항 연산자 — 순서가 다름!
```python
# Python — 값을 앞에
y = "양수" if x > 0 else "0 이하"

# C/C++/C# — 조건을 앞에
# y = (x > 0) ? "양수" : "0 이하";
```

읽을 때: **"x > 0이면 '양수', 아니면 '0 이하'"** — 영어 자연어 순서.

### Walrus 연산자 `:=` (3.8+) — 할당 + 조건 한 번에

```python
# 옛날 방식
data = input("입력? ")
if data:
    print(f"받음: {data}")

# Walrus
if (data := input("입력? ")):
    print(f"받음: {data}")
```

C에선 자연스러운 `if ((data = read()) != NULL)` 같은 패턴을 파이썬에서도 가능하게 만든 문법.

> 💡 **3.8 미만**에서는 `:=` 못 씀. 우리는 3.12라 OK.

---

## 2. `for` — **파이썬의 for는 for-each 만 있음**

```python
fruits = ["사과", "바나나", "체리"]
for fruit in fruits:
    print(fruit)
```

C의 `for (int i = 0; i < n; i++)` 같은 카운터 기반 for는 **없습니다**.

### C 스타일이 필요하면 `range()`

```python
# C: for (int i = 0; i < 5; i++) print(i);
for i in range(5):              # 0, 1, 2, 3, 4
    print(i)

range(5)        # 0..4 (5 미포함)
range(2, 8)     # 2..7
range(0, 10, 2) # 0, 2, 4, 6, 8
range(10, 0, -1)# 10, 9, ..., 1
```

> ⚠️ **range는 list가 아니라 "range 객체"** (lazy). 메모리 효율적. 챕터 11에서 자세히.
> `list(range(5))` 로 진짜 리스트로 만들 수 있음.

### 인덱스 + 값 함께 — `enumerate()`

```python
fruits = ["사과", "바나나", "체리"]

# C 스타일이라면:
# for (int i = 0; i < fruits.size(); i++) cout << i << ": " << fruits[i];

# Python 관용구:
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")
# 0: 사과
# 1: 바나나
# 2: 체리

# 시작 인덱스 바꾸기
for i, fruit in enumerate(fruits, start=1):
    print(f"{i}. {fruit}")
```

### 두 리스트 평행 순회 — `zip()`

```python
names = ["Alice", "Bob", "Charlie"]
ages  = [30, 25, 35]

for name, age in zip(names, ages):
    print(f"{name}: {age}세")
```

길이가 다르면 **짧은 쪽에 맞춤**. 엄격한 매칭 원하면 `zip(..., strict=True)` (3.10+) 사용.

### 딕셔너리 순회

```python
person = {"name": "Claude", "age": 5}

for key in person:                  # 기본은 키만
    print(key)

for value in person.values():       # 값만
    print(value)

for key, value in person.items():   # 키-값 동시 — 가장 흔한 패턴
    print(f"{key} = {value}")
```

---

## 3. `while` 루프

```python
count = 0
while count < 5:
    print(count)
    count += 1
```

기본은 C와 같음. **`do-while` 은 없음**.

### `do-while` 흉내 내기

```python
# C: do { ... } while (cond);
while True:
    answer = input("yes 또는 no: ")
    if answer in ("yes", "no"):
        break
```

이 **"`while True` + `break`"** 패턴은 파이썬에서 매우 흔함.

### Walrus와 결합 — 입력 종료까지 읽기

```python
while (line := input()) != "":
    print(f"받음: {line}")
print("종료")
```

C의 `while ((line = readline()) != NULL)` 패턴.

---

## 4. `break` / `continue` / `pass`

```python
for n in range(10):
    if n == 3:
        continue        # 이번 반복 건너뜀 (C와 같음)
    if n == 7:
        break           # 루프 종료 (C와 같음)
    print(n)
# 0, 1, 2, 4, 5, 6
```

### `pass` — 빈 블록을 채우는 키워드

```python
# 파이썬은 빈 블록 허용 안 함 (들여쓴 코드가 반드시 있어야)
def todo():
    pass            # "아무것도 안 함"을 명시

if x > 0:
    pass            # 나중에 채울 자리

class Foo:
    pass            # 빈 클래스
```

> **C/C++/C#엔 없는 키워드.** C는 빈 블록 `{}` 허용, Python은 들여쓴 문장이 최소 한 개 필요해서 `pass`가 필요.

### `...` (Ellipsis) — pass와 비슷

```python
def will_implement_later():
    ...             # pass와 거의 같음. 미구현 표시 관용구
```

---

## 5. ⭐ `for-else` / `while-else` — **파이썬 특이 기능**

다른 언어엔 거의 없는 기능. 처음 보면 헷갈림.

```python
for n in range(10):
    if n == 5:
        break
else:
    print("break 안 됐음")  # ← 안 출력됨 (break가 일어났으니까)

for n in range(10):
    if n == 100:
        break               # 100은 못 만남
else:
    print("break 안 됐음")  # ← 출력됨
```

### 룰
- **`break` 없이 루프가 끝났을 때** `else` 블록 실행
- **`break`로 빠져나오면** `else` 블록 **건너뜀**

### 진짜 유용한 패턴 — "찾았으면 처리, 못 찾았으면 다른 행동"

```python
# 옛날 C 스타일
found = False
for item in items:
    if item == target:
        found = True
        break
if not found:
    print("못 찾음")

# 파이썬 관용구
for item in items:
    if item == target:
        print("찾음!")
        break
else:                        # for 의 else
    print("못 찾음")          # 별도의 found 플래그 불필요
```

`while-else` 도 같은 원리.

> 💡 처음엔 헷갈리지만 익숙해지면 깔끔함. **"for가 정상 종료됐을 때"의 부록 블록**으로 기억.

---

## 6. `match` / `case` — 패턴 매칭 (Python 3.10+)

C/C++/C#의 `switch`와 **이름은 비슷하지만 본질이 다릅니다.**
- `switch`: 단순 값 비교
- `match`: **구조 분해 + 패턴 매칭** (Rust/Scala/Haskell의 그것)

### 기본 — switch 흉내

```python
def status_message(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500:
            return "Server Error"
        case _:                 # default (와일드카드)
            return f"Unknown: {code}"
```

> ⚠️ **fall-through 없음.** C의 `case 1: case 2:` 같은 누적 X. 명시적으로 묶으려면 `|`:
> ```python
> case 200 | 201 | 204:
>     return "Success"
> ```

### 진짜 위력 — 구조 분해

```python
def describe(point):
    match point:
        case (0, 0):
            return "원점"
        case (x, 0):
            return f"x축 위 ({x}, 0)"
        case (0, y):
            return f"y축 위 (0, {y})"
        case (x, y):
            return f"좌표 ({x}, {y})"
        case _:
            return "튜플 아님"

print(describe((0, 0)))        # 원점
print(describe((5, 0)))        # x축 위 (5, 0)
print(describe((3, 4)))        # 좌표 (3, 4)
```

### 클래스 패턴 — 객체 분해

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

def describe(p):
    match p:
        case Point(x=0, y=0):
            return "원점"
        case Point(x=0):
            return f"y축 (y={p.y})"
        case Point(x=x, y=y):
            return f"({x}, {y})"
```

C#의 8.0+ pattern matching과 매우 비슷.

### 가드 (when 절)

```python
match age:
    case n if n < 0:
        return "음수 나이?"
    case n if n < 18:
        return "미성년자"
    case n if n >= 18:
        return "성인"
```

`case 패턴 if 조건` — C# `case n when n < 18` 와 동일.

### 리스트 패턴 + `*` 와일드카드

```python
match items:
    case []:
        print("빈 리스트")
    case [x]:
        print(f"하나만: {x}")
    case [x, y]:
        print(f"두 개: {x}, {y}")
    case [x, *rest]:
        print(f"첫 {x}, 나머지 {rest}")
```

---

## 7. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| `else if` | ❌ `elif` |
| `if (x > 0)` 의 괄호 | 가능하지만 **불필요**. `if x > 0:` |
| `for (int i = 0; i < n; i++)` | ❌ 없음. `for i in range(n):` |
| `do-while` | ❌ 없음. `while True: ... if 조건: break` |
| `switch` | ❌ `match` (3.10+) — 단순 비교는 if/elif도 OK |
| `goto` | ❌ 없음 (영원히) |
| `(cond) ? a : b` | ❌ `a if cond else b` (순서 다름) |
| `++i`, `i++` | ❌ `i += 1` |
| `case 1: case 2:` 누적 | ❌ `case 1 \| 2:` 로 명시적 묶음 |
| `case 1: ... break;` | ❌ **fall-through 없음**. `break` 불필요 (자동) |

---

## 8. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_if.py` | `if/elif/else`, 삼항, walrus |
| `02_for.py` | for-each, range, enumerate, zip, dict 순회 |
| `03_while.py` | while, break/continue, do-while 흉내, walrus |
| `04_for_else.py` | for-else / while-else 의 진짜 활용 |
| `05_match.py` | match 패턴 매칭 (3.10+) 종합 |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. `else if` 가 아니라 무엇을 쓰는가?
2. `for (int i = 0; i < n; i++)` 를 파이썬으로 어떻게 쓰나?
3. 두 리스트를 평행하게 순회하려면 어떤 함수?
4. for-else의 else가 실행되는 조건은?
5. `match`가 C의 `switch`와 본질적으로 다른 점은?
6. 빈 함수를 정의할 때 어떤 키워드?
7. 삼항 연산자 `(x > 0) ? "양" : "음"` 을 파이썬으로?

---

## 다음 챕터

→ **04. 컬렉션 자료형** — list, tuple, dict, set, 슬라이싱, 컴프리헨션
