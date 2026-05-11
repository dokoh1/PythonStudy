# 05. 함수

## 🎯 이 챕터에서 배우는 것
- `def` 정의, `return`, docstring
- 4가지 인자 종류: **위치 / 키워드 / 기본값 / 가변(`*args`/`**kwargs`)**
- 람다 (`lambda`) — 익명 함수
- **함수도 객체** — first-class citizen
- 스코프 — **LEGB** 규칙, `global` / `nonlocal`
- 클로저 — 데코레이터의 기초 (챕터 13 예고)
- ⚠️ **Mutable Default Argument 함정** — 가장 유명한 파이썬 버그

---

## 1. 함수 정의

```python
def greet(name):                     # 헤더 — 콜론 필수
    """인사말을 출력하는 함수."""    # docstring (선택, 권장)
    print(f"안녕, {name}!")
    return None                       # 명시적 (생략하면 자동)

greet("Claude")
```

### C/C++/C#과 차이
| | C/C++/C# | **Python** |
|---|---|---|
| 반환 타입 명시 | 필수 (`int`, `void`...) | 없음 (타입 힌트 선택) |
| 인자 타입 명시 | 필수 | 없음 (타입 힌트 선택) |
| 본문 | `{ ... }` | 들여쓰기 |
| 반환 없으면 | `void` 명시 | `None` 자동 반환 |
| 진입점 | `main()` 필수 | 없음 (관례 `if __name__ == "__main__":`) |

### Docstring — 함수 설명
```python
def add(a, b):
    """두 수의 합을 반환한다.

    Args:
        a: 첫 번째 수
        b: 두 번째 수

    Returns:
        a + b
    """
    return a + b

print(add.__doc__)        # docstring 추출
help(add)                  # 대화형 도움말
```

---

## 2. 인자 종류 4가지

### (1) 위치 인자 (Positional)
```python
def divide(a, b):
    return a / b

divide(10, 2)            # 위치로 매핑: a=10, b=2
```

### (2) 키워드 인자 (Keyword)
```python
divide(a=10, b=2)        # 이름으로 매핑
divide(b=2, a=10)        # 순서 무관!
```

### (3) 기본값 인자 (Default)
```python
def greet(name, greeting="안녕"):
    print(f"{greeting}, {name}!")

greet("Claude")                       # 안녕, Claude!
greet("Claude", "Hello")               # Hello, Claude!
greet("Claude", greeting="Hi")         # Hi, Claude!
```

> ⚠️ **기본값은 함수 정의 시점에 한 번만 평가됨**. mutable 기본값 절대 금지 (섹션 9).

### (4) 가변 인자 — `*args`, `**kwargs`

```python
def total(*args):                    # 위치 인자를 튜플로 모음
    return sum(args)

total(1, 2, 3)                        # 6
total(1, 2, 3, 4, 5)                  # 15


def info(**kwargs):                   # 키워드 인자를 dict로 모음
    for k, v in kwargs.items():
        print(f"  {k} = {v}")

info(name="Claude", age=5, lang="Python")
```

> **C# 대응**:
> - `*args` ≈ `params object[]`
> - `**kwargs` ≈ 직접 대응 없음 (Dictionary로 받는 정도)

### 모두 조합
```python
def func(a, b=10, *args, **kwargs):
    print(f"a={a}, b={b}, args={args}, kwargs={kwargs}")

func(1, 2, 3, 4, x=5, y=6)
# a=1, b=2, args=(3, 4), kwargs={'x': 5, 'y': 6}
```

### `*` / `**` 펼치기 (호출 시)
```python
nums = [1, 2, 3]
print(*nums)             # print(1, 2, 3) — 펼침

config = {"sep": " / ", "end": "!\n"}
print("a", "b", "c", **config)        # print("a", "b", "c", sep=" / ", end="!\n")
```

---

## 3. positional-only / keyword-only (3.8+)

```python
def f(a, b, /, c, d, *, e, f):
    #     ↑  pos-only │  ↑  kw-only
    pass

f(1, 2, 3, 4, e=5, f=6)              # ✅
f(1, 2, c=3, d=4, e=5, f=6)          # ✅
f(a=1, b=2, ...)                      # ❌ a, b는 키워드로 못 줌
f(1, 2, 3, 4, 5, 6)                   # ❌ e, f는 키워드로만
```

- `/` 앞은 **위치로만** (이름으로 못 부름)
- `*` 뒤는 **키워드로만**

> 표준 라이브러리에서 자주 보임 — `dict.fromkeys`, `range` 등이 positional-only.

---

## 4. 여러 값 반환 — 튜플 활용

```python
def divmod_(a, b):
    return a // b, a % b              # 튜플 반환 (괄호 생략 OK)

q, r = divmod_(17, 5)                 # 언패킹

# 더 명시적으로 — namedtuple / dataclass
from collections import namedtuple
Result = namedtuple("Result", ["quotient", "remainder"])

def divmod2(a, b):
    return Result(a // b, a % b)

r = divmod2(17, 5)
print(r.quotient, r.remainder)         # 필드 이름 접근
```

C/C++ 방식 (`out` 매개변수, `int*` 등)은 파이썬에선 거의 안 씀. **튜플 반환이 표준**.

---

## 5. 람다 — 익명 함수

```python
square = lambda x: x * x
square(5)                             # 25

# def와 동등 (그러나 짧을 때만 사용)
def square(x):
    return x * x
```

**제약**:
- **단일 표현식만** 가능 (문장 못 씀)
- 이름 없음
- 디버그 시 추적 어려움

### 진짜 활용 — 함수를 인자로 넘길 때

```python
nums = [3, 1, 4, 1, 5, 9, 2, 6]
sorted(nums, key=lambda x: -x)        # 내림차순
sorted(words, key=lambda w: len(w))   # 길이순

list(map(lambda x: x*x, nums))        # [9,1,16,...] (컴프리헨션이 더 흔함)
list(filter(lambda x: x > 3, nums))   # [4, 5, 9, 6]
```

> **권장**: 람다 1줄 넘어가면 그냥 `def`로 빼세요. 가독성↑.

---

## 6. 함수도 객체 (first-class)

C/C++/C#처럼 함수가 "특별한 무엇"이 아닙니다. **그냥 객체**예요.

```python
def greet(name):
    return f"안녕, {name}"

# 변수에 할당
say_hi = greet
say_hi("Claude")                      # "안녕, Claude"

# 리스트에 담기
funcs = [str.upper, str.lower, str.title]
for f in funcs:
    print(f("Hello World"))

# 함수 인자로 넘기기 (콜백)
def apply(f, x):
    return f(x)

apply(square, 5)                      # 25

# 함수가 함수를 반환
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

double = make_multiplier(2)
double(7)                             # 14
```

---

## 7. ⭐ 스코프 — LEGB 규칙

이름을 찾는 순서:

```
L (Local)         — 현재 함수 안
E (Enclosing)     — 감싸는 함수 (중첩 함수일 때)
G (Global)        — 모듈 최상위
B (Built-in)      — 내장 (print, len, ...)
```

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)        # local
    inner()
    print(x)            # enclosing

outer()
print(x)                 # global
```

### `global` 키워드
```python
counter = 0

def increment():
    global counter       # 안 쓰면 새 local 변수 만듦
    counter += 1

increment()
print(counter)           # 1
```

### `nonlocal` — 감싸는 함수의 변수 (C#엔 없음)
```python
def outer():
    x = 10
    def inner():
        nonlocal x       # 바깥 함수의 x를 수정
        x = 20
    inner()
    print(x)             # 20
```

> ⚠️ **`global`/`nonlocal` 없이 함수 안에서 할당하면 무조건 새 local 변수가 만들어짐.**

### 블록 스코프 ❌ — 함수 스코프만 있음
```python
if True:
    y = 5
print(y)                  # ✅ 5  (C/C++/C#이면 에러)

for i in range(3):
    pass
print(i)                  # ✅ 2  (루프 후에도 살아있음!)
```

C/C++/C#과 가장 헷갈리는 부분. **for/if/while 블록은 새 스코프를 만들지 않음**. 함수 단위로만 스코프가 나뉨.

---

## 8. 클로저 (Closure) — 데코레이터의 기반

함수가 정의될 때의 **외부 변수를 기억**하는 능력.

```python
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

counter = make_counter()
counter()                  # 1
counter()                  # 2
counter()                  # 3

counter2 = make_counter()  # 새로운 클로저
counter2()                 # 1  (counter와 독립)
```

`make_counter` 가 끝났는데도 `count`가 살아있어요. `increment`가 그 변수를 **가두고 있음** (closed over). C++의 lambda capture, C#의 Action/Func 클로저와 같은 개념.

### 활용 — 함수 팩토리
```python
def power(n):
    return lambda x: x ** n

square = power(2)
cube = power(3)

square(4)                  # 16
cube(4)                    # 64
```

---

## 9. ⚠️ Mutable Default Argument — 가장 유명한 파이썬 버그

```python
def add_item(item, container=[]):     # ❌ 위험!
    container.append(item)
    return container

print(add_item(1))                    # [1]
print(add_item(2))                    # [1, 2]   ← 어??
print(add_item(3))                    # [1, 2, 3] ← 누적됨!!
```

### 왜?
**기본값은 함수 정의 시점에 한 번만 평가**되어 함수 객체에 저장됨. 같은 리스트를 모든 호출이 공유.

### 해결 — `None` 이후 안에서 새로 만들기
```python
def add_item(item, container=None):
    if container is None:
        container = []
    container.append(item)
    return container
```

> **C/C++/C#엔 이 함정이 없음** — 기본값이 매 호출마다 평가됨. Python만의 특징.

---

## 10. 타입 힌트 (예고만 — 챕터 15에서 자세히)

```python
def add(a: int, b: int) -> int:
    return a + b

def greet(name: str = "익명") -> None:
    print(f"안녕, {name}")
```

- **런타임에 강제 X** (코멘트일 뿐)
- mypy/Pylance 같은 도구가 정적 검사
- 우리 VSCode 설정에서 Pylance 켜둬서 IDE에서 경고 표시됨

---

## 11. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| 반환 타입 명시 | ❌ (타입 힌트는 선택) |
| 함수 오버로딩 | ❌ 같은 이름 여러 시그니처 X. 마지막 정의가 덮어씀 |
| `void` | ❌ — 그냥 None 반환 |
| `out` / `ref` 매개변수 | ❌ 튜플 반환으로 대체 |
| `if (x) { y = 5; } print(y);` | ✅ Python에선 됨 (블록 스코프 X) |
| 기본값 인자에 `[]` `{}` | ❌ 위험! 매 호출마다 공유됨 |
| `static` 변수 | ❌ — 클로저나 함수 어트리뷰트로 대체 |
| `private` 함수 | ❌ — 관례적으로 `_` 접두사 (`_helper`) |

---

## 12. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_basic.py` | def, return, docstring, 다중 반환 |
| `02_arguments.py` | 위치/키워드/기본값 인자 |
| `03_args_kwargs.py` | `*args`, `**kwargs`, 펼치기 |
| `04_lambda.py` | 람다, 함수가 객체임을 보여주는 예 |
| `05_scope.py` | LEGB, global, nonlocal, 블록 스코프 함정 |
| `06_closure.py` | 클로저, 함수 팩토리 |
| `07_pitfalls.py` | mutable default 함정 + 해결 |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. `def f(): pass` 의 반환값은?
2. 키워드 인자만 받게 하려면 시그니처를 어떻게?
3. `*args` 와 `**kwargs` 의 차이는?
4. 함수 안에서 `x = 5` 했을 때, 바깥의 `x`를 바꾸려면 무슨 키워드?
5. `def f(items=[]):` 이 왜 위험한가?
6. for 루프 변수 `i` 가 루프 끝난 후에도 살아있는가?
7. 람다로 `if-else` 분기를 표현할 수 있나? (가능, 단 표현식 형태로)

---

## 다음 챕터

→ **06. 문자열 다루기** — f-string, 주요 메서드, 정규식 기초
