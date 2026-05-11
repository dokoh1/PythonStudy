# 04. 컬렉션 자료형

## 🎯 이 챕터에서 배우는 것
- **4대 컬렉션**: `list`, `tuple`, `dict`, `set`
- **슬라이싱** `[start:stop:step]` — 파이썬의 강력한 문법
- **튜플 언패킹** + `*` starred unpacking
- **컴프리헨션** — 리스트·딕셔너리·집합·제너레이터를 한 줄로
- 공통 내장 함수 — `len`, `sum`, `max`, `min`, `sorted`, `reversed`, `any`, `all`
- 얕은 복사 vs 깊은 복사

---

## 1. 4대 컬렉션 한눈에

| | **list** | **tuple** | **dict** | **set** |
|---|---|---|---|---|
| 표기 | `[1, 2, 3]` | `(1, 2, 3)` | `{"a": 1}` | `{1, 2, 3}` |
| 변경 가능? | ✅ Mutable | ❌ Immutable | ✅ Mutable | ✅ Mutable |
| 순서 보존? | ✅ | ✅ | ✅ (3.7+) | ❌ |
| 중복 허용? | ✅ | ✅ | 키 ❌, 값 ✅ | ❌ |
| 인덱싱? | ✅ `lst[0]` | ✅ `tpl[0]` | 키로 `d["a"]` | ❌ |
| C++/C# 대응 | `vector` / `List` | (immutable tuple) | `unordered_map` / `Dictionary` | `unordered_set` / `HashSet` |

---

## 2. List — 동적 배열

### 만들기
```python
empty = []
nums = [1, 2, 3]
mixed = [1, "hi", 3.14, True, None, [1, 2]]   # 타입 섞여도 OK
from_iter = list(range(5))                     # [0, 1, 2, 3, 4]
repeated = [0] * 5                              # [0, 0, 0, 0, 0]
```

### 자주 쓰는 메서드 (in-place 수정)
```python
nums = [3, 1, 4, 1, 5]

nums.append(9)              # 끝에 추가 → [3,1,4,1,5,9]
nums.extend([2, 6])         # 다른 iterable 합치기 → [...,2,6]
nums.insert(0, 100)         # 인덱스 0에 100 삽입
nums.remove(1)              # 값 1을 찾아 첫 번째만 제거
last = nums.pop()           # 끝 원소 꺼내기 (반환)
first = nums.pop(0)         # 인덱스 0 꺼내기
nums.sort()                 # 제자리 정렬 (in-place)
nums.sort(reverse=True)     # 내림차순
nums.reverse()              # 뒤집기
i = nums.index(4)           # 값 4의 인덱스
n = nums.count(1)           # 1의 개수
nums.clear()                # 비우기
```

### 새 객체를 반환하는 함수 (원본 안 건드림)
```python
sorted_nums = sorted(nums)              # 새 정렬 리스트 반환
reversed_iter = reversed(nums)          # 역순 이터레이터 (list로 변환 필요)
new = nums + [10, 20]                   # 합치기 (새 리스트)
double = nums * 2                       # 반복 (새 리스트)
```

> ⚠️ **`sort()` vs `sorted()`** — 매우 중요한 구분
> - `nums.sort()` — 원본 변경, **반환값 None**
> - `sorted(nums)` — 원본 그대로, **새 리스트 반환**
> - C#의 `List.Sort()` vs `Enumerable.OrderBy()` 와 같은 차이

---

## 3. ⭐ Slicing `[start:stop:step]`

이거 진짜 강력해요. C++/C#엔 비슷한 게 없어요.

```python
s = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

s[2:5]      # [2, 3, 4]      ← 인덱스 2부터 5미만
s[:3]       # [0, 1, 2]      ← 처음부터 3미만
s[7:]       # [7, 8, 9]      ← 7부터 끝까지
s[:]        # [0, 1, 2,..9]  ← 전체 복사
s[::2]      # [0, 2, 4, 6, 8] ← step=2
s[::-1]     # [9, 8,..0]      ← 뒤집기 관용구!
s[1:8:2]    # [1, 3, 5, 7]   ← 1부터 8미만, step=2
```

### 음수 인덱스
```python
s[-1]       # 9   (마지막)
s[-3:]      # [7, 8, 9]   (끝에서 3개)
s[:-2]      # [0..7]      (마지막 2개 제외)
```

### 슬라이스로 대입 / 삭제
```python
s[2:5] = [99, 99]           # 인덱스 2~4를 [99, 99]로 교체
s[::2] = [0]*5              # step 슬라이스에 대입은 길이 일치해야
del s[1:3]                  # 부분 삭제
```

### 문자열에도 똑같이 적용
```python
"Hello, World!"[7:12]       # 'World'
"Python"[::-1]              # 'nohtyP' (뒤집기)
```

---

## 4. Tuple — 불변 리스트

### 만들기
```python
empty = ()
single = (42,)              # ⚠️ 콤마 필수! (42)는 그냥 정수
pair = (1, 2)
no_paren = 1, 2, 3          # 괄호 없어도 됨 — 콤마가 만든다
from_iter = tuple([1, 2, 3])
```

### 왜 tuple이 필요한가?
- **불변** → 딕셔너리 키로 사용 가능, 안전한 함수 반환
- **약간 빠름** — 메모리 효율적
- **의미적 단위** — "이 값들은 함께 다닌다"
- 함수에서 여러 값 반환할 때 자연스럽게 사용

### 튜플 언패킹 — **자주 씀**
```python
point = (3, 4)
x, y = point                # 분해
print(x, y)                 # 3 4

# 함수에서 여러 값 반환
def divmod_(a, b):
    return a // b, a % b    # 튜플로 반환 (괄호 없어도 됨)

quot, rem = divmod_(17, 5)  # 언패킹
```

### `*` Starred Unpacking — 강력
```python
nums = [1, 2, 3, 4, 5]
first, *rest = nums         # first=1, rest=[2,3,4,5]
*init, last = nums          # init=[1,2,3,4], last=5
first, *mid, last = nums    # mid=[2,3,4]
```

> 💡 **C#의 `var (a, b) = tuple`** 과 비슷하지만 `*` 와일드카드로 더 강력.

---

## 5. Dict — 키-값 저장소

### 만들기
```python
empty = {}
person = {"name": "Claude", "age": 5}
from_pairs = dict([("a", 1), ("b", 2)])
from_kwargs = dict(name="Claude", age=5)
```

### 접근 / 수정
```python
person["name"]              # "Claude"
person["age"] = 6           # 수정
person["lang"] = "Python"   # 추가 (없는 키면 생성)
del person["age"]           # 삭제

"name" in person            # True (키 존재 검사)
```

### `get` — 키가 없을 때 안전하게
```python
person.get("email")             # None (KeyError 안 남)
person.get("email", "없음")     # "없음" (기본값 지정)
```

### `setdefault` — 없으면 만들고 가져오기
```python
counts = {}
for ch in "abracadabra":
    counts.setdefault(ch, 0)
    counts[ch] += 1
```

### `update` — 다른 dict 합치기
```python
d = {"a": 1}
d.update({"b": 2, "c": 3})         # d = {"a":1, "b":2, "c":3}
d |= {"d": 4}                      # 3.9+ 병합 연산자
```

### 순회 — `.items()` 가 가장 흔함
```python
for key, value in person.items():
    print(f"{key} = {value}")
```

### 3.7+ 보장 — 삽입 순서 보존
- 옛날엔 dict 순서가 무작위였음
- 3.7부터 **삽입 순서 보존이 언어 스펙**으로 못박힘
- `OrderedDict` 거의 안 씀 (특수한 경우만)

---

## 6. Set — 중복 없는 집합

### 만들기
```python
empty = set()                # ⚠️ {} 는 빈 dict! set 아님
nums = {1, 2, 3, 1, 2}       # → {1, 2, 3}
from_iter = set([1, 2, 2, 3])
from_str = set("hello")      # {'h', 'e', 'l', 'o'}
```

### 메서드
```python
s = {1, 2, 3}
s.add(4)                     # {1, 2, 3, 4}
s.discard(2)                 # 2 제거 (없어도 에러 X)
s.remove(3)                  # 제거 (없으면 KeyError)
1 in s                       # True (매우 빠름 — O(1))
```

### 집합 연산자 — **수학 기호 그대로**
```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b          # 합집합 {1,2,3,4,5,6}
a & b          # 교집합 {3, 4}
a - b          # 차집합 {1, 2}
a ^ b          # 대칭차 {1,2,5,6}

a.union(b)             # | 와 같음
a.intersection(b)      # &
a.difference(b)        # -
a.symmetric_difference(b)  # ^
```

### 활용 — 중복 제거
```python
items = [1, 2, 3, 2, 1, 4, 5, 5]
unique = list(set(items))    # 중복 제거 (단, 순서는 안 보장)

# 순서 보존하면서 중복 제거 (3.7+ dict 활용)
unique_ordered = list(dict.fromkeys(items))
```

---

## 7. ⭐ 컴프리헨션 — 한 줄로 컬렉션 만들기

이게 파이썬의 시그니처 문법이에요.

### 리스트 컴프리헨션
```python
# 옛날 방식
squares = []
for x in range(10):
    squares.append(x * x)

# 컴프리헨션
squares = [x * x for x in range(10)]
```

### 필터 (조건) 추가
```python
# 짝수만
evens = [x for x in range(20) if x % 2 == 0]

# 양수만 제곱
arr = [-2, -1, 0, 1, 2, 3]
pos_sq = [x*x for x in arr if x > 0]    # [1, 4, 9]
```

### 변환
```python
words = ["hello", "world"]
upper = [w.upper() for w in words]      # ['HELLO', 'WORLD']
lengths = [len(w) for w in words]       # [5, 5]
```

### 중첩 (다중 for)
```python
# C 스타일이라면 2중 루프
pairs = [(x, y) for x in range(3) for y in range(3)]
# [(0,0), (0,1), ..., (2,2)]

# 중첩 리스트 펼치기
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [v for row in nested for v in row]   # [1,2,3,4,5,6,7,8,9]
```

### Dict / Set / Generator 컴프리헨션
```python
# dict comprehension
sq_dict = {x: x*x for x in range(5)}        # {0:0, 1:1, 2:4, 3:9, 4:16}
inverted = {v: k for k, v in sq_dict.items()}  # 키-값 뒤집기

# set comprehension
unique_lengths = {len(w) for w in ["hi", "world", "py"]}

# generator expression — 괄호! (lazy)
gen = (x*x for x in range(10))
sum(x*x for x in range(10))           # 285  (괄호 안에선 () 생략 가능)
```

### 가독성 한도 — 너무 욕심 부리지 말기
```python
# OK
[x*y for x in range(5) for y in range(5) if x != y]

# 가독성 죽음 — 차라리 일반 for문
[(x, y, z) for x in range(10) for y in range(10) for z in range(10)
          if x*x + y*y == z*z and x < y < z]
```

> 💡 **C# LINQ와 위치는 같지만 문법은 다름**:
> - LINQ: `from x in nums where x > 0 select x*x`
> - Python: `[x*x for x in nums if x > 0]`

---

## 8. 공통 내장 함수 — 모든 컬렉션에 동작

```python
nums = [3, 1, 4, 1, 5, 9, 2, 6]

len(nums)              # 8
sum(nums)              # 31
max(nums)              # 9
min(nums)              # 1
sorted(nums)           # [1, 1, 2, 3, 4, 5, 6, 9] (새 리스트)
sorted(nums, reverse=True)
list(reversed(nums))   # [6, 2, 9, 5, 1, 4, 1, 3]

any([0, 0, 1, 0])      # True (하나라도 truthy)
all([1, 1, 1])         # True (전부 truthy)
all([1, 0, 1])         # False
```

### `sorted` 의 `key` 파라미터 — 매우 자주 씀
```python
words = ["banana", "apple", "cherry"]

sorted(words)                       # 알파벳 순
sorted(words, key=len)              # 길이 순 ['apple', 'banana', 'cherry']
sorted(words, key=str.lower)        # 대소문자 무시
sorted(words, key=lambda w: -len(w))  # 길이 내림차순
```

C# LINQ의 `OrderBy(x => x.Length)` 와 같은 위치.

---

## 9. ⚠️ 얕은 복사 vs 깊은 복사

```python
a = [1, 2, 3]
b = a                   # 같은 객체! (참조 공유)
b.append(4)
print(a)                # [1, 2, 3, 4] — a도 변경됨!

# 진짜 복사 — 3가지 방법
b = a[:]                # 슬라이싱 (얕은 복사)
b = list(a)             # 생성자
b = a.copy()            # 메서드

# 중첩이 있을 땐 얕은 복사 부족
nested = [[1, 2], [3, 4]]
shallow = nested[:]
shallow[0].append(99)   # nested[0]도 변함! 같은 내부 리스트 참조

# 깊은 복사
import copy
deep = copy.deepcopy(nested)   # 완전 분리
```

> **C#과 비슷한 함정**: `List<List<int>>` 의 `ToList()` 는 얕은 복사. C++ STL의 vector도 마찬가지.

---

## 10. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| `{}` 는 빈 set | ❌ 빈 **dict**. 빈 set은 `set()` |
| 튜플 만들기 `(42)` | ❌ 그냥 정수. 한 원소 튜플은 `(42,)` |
| `list.sort()` 가 정렬된 리스트 반환 | ❌ None 반환. 새 리스트 원하면 `sorted()` |
| `s[1:5]` 는 인덱스 1~5 | ❌ 1~4 (5는 미포함) |
| 슬라이스가 원본 변경 | ❌ 새 객체 반환 (얕은 복사) |
| `dict[키]` 가 없는 키 | ❌ `KeyError`. 안전하게는 `dict.get(키)` |
| `++`로 추가 | ❌ `lst.append(x)` |
| 리스트 합치기 `lst1.append(lst2)` | ❌ 그러면 lst2가 통째로 한 원소가 됨. `extend` 또는 `+` 사용 |

---

## 11. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_list.py` | 리스트 생성·메서드·sort vs sorted |
| `02_slicing.py` | 슬라이싱 마스터 |
| `03_tuple.py` | 튜플, 언패킹, starred |
| `04_dict.py` | 딕셔너리 메서드, 순회, get/setdefault |
| `05_set.py` | 집합 연산 |
| `06_comprehension.py` | 리스트·딕셔너리·셋·제너레이터 컴프리헨션 |
| `07_common_ops.py` | sorted/key, sum, any/all, 복사 함정 |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. `list`와 `tuple`의 가장 큰 차이는?
2. `s[::-1]` 은 무슨 뜻?
3. `s[2:5]` 는 정확히 어느 인덱스?
4. `nums.sort()` 의 반환값은?
5. `{}` 는 빈 set인가 빈 dict인가?
6. `dict["없는키"]` 와 `dict.get("없는키")` 의 차이는?
7. `[x*x for x in range(5) if x % 2 == 0]` 의 결과는?
8. `a = [1,2,3]; b = a; b.append(4)` 후 a는?
9. 두 리스트의 공통 원소를 구하는 가장 짧은 방법은?

---

## 다음 챕터

→ **05. 함수** — `def`, 인자 종류, 람다, 스코프
