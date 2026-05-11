# dict — 키-값 저장소 (C++ unordered_map / C# Dictionary)
# 실행: python 04_dict.py

print("=" * 50)
print("1. 만들기")
print("=" * 50)

empty = {}
person = {"name": "Claude", "age": 5}
from_pairs = dict([("a", 1), ("b", 2)])
from_kwargs = dict(name="Alice", age=30)        # 키워드 인자로
from_zip = dict(zip(["a", "b", "c"], [1, 2, 3]))

print(f"person      = {person}")
print(f"from_pairs  = {from_pairs}")
print(f"from_kwargs = {from_kwargs}")
print(f"from_zip    = {from_zip}")


print()
print("=" * 50)
print("2. 접근 / 추가 / 삭제")
print("=" * 50)

d = {"name": "Claude", "age": 5}

# 접근
print(f"d['name']   = {d['name']}")

# 없는 키 — KeyError!
try:
    d["email"]
except KeyError as e:
    print(f"d['email']  → KeyError: {e}")

# 안전한 접근 — get
print(f"d.get('email')         = {d.get('email')}")           # None
print(f"d.get('email', '없음')  = {d.get('email', '없음')}")

# 추가 / 수정 (구문 동일)
d["age"] = 6                    # 수정
d["lang"] = "Python"            # 추가
print(f"수정/추가 후: {d}")

# 삭제
del d["age"]                    # del 문
print(f"del d['age']: {d}")

removed = d.pop("lang")         # 키 제거 + 값 반환
print(f"d.pop('lang') = {removed}, → {d}")


print()
print("=" * 50)
print("3. 키 존재 검사")
print("=" * 50)

d = {"a": 1, "b": 2, "c": 3}
print(f"'a' in d        → {'a' in d}")
print(f"'z' in d        → {'z' in d}")
print(f"'z' not in d    → {'z' not in d}")


print()
print("=" * 50)
print("4. setdefault — 없으면 만들고 가져오기")
print("=" * 50)

# 카운트 패턴
counts = {}
for ch in "abracadabra":
    counts.setdefault(ch, 0)
    counts[ch] += 1

print(f"counts = {counts}")

# defaultdict가 더 깔끔 (collections 모듈)
from collections import defaultdict
counts2 = defaultdict(int)              # 기본값 0
for ch in "abracadabra":
    counts2[ch] += 1                    # 키 없으면 자동으로 0 만들고 +1
print(f"defaultdict = {dict(counts2)}")


print()
print("=" * 50)
print("5. update / 병합 연산자")
print("=" * 50)

d1 = {"a": 1, "b": 2}
d2 = {"b": 99, "c": 3}

# update — in-place
d1_copy = dict(d1)
d1_copy.update(d2)
print(f"update() : {d1_copy}")              # b는 d2 값으로 덮임

# 병합 연산자 | (3.9+) — 새 dict
merged = d1 | d2
print(f"d1 | d2  : {merged}")                # 새 dict

# in-place 병합 |=
d1_copy = dict(d1)
d1_copy |= d2
print(f"|=       : {d1_copy}")


print()
print("=" * 50)
print("6. 순회")
print("=" * 50)

person = {"name": "Claude", "age": 5, "lang": "Python"}

print("[키만]")
for k in person:
    print(f"  {k}")

print("[값만]")
for v in person.values():
    print(f"  {v}")

print("[키 + 값 — 가장 흔함]")
for k, v in person.items():
    print(f"  {k} = {v}")


print()
print("=" * 50)
print("7. 3.7+ 보장 — 삽입 순서 보존")
print("=" * 50)

d = {}
d["c"] = 3
d["a"] = 1
d["b"] = 2

# 삽입 순서 그대로 출력됨 (3.7+)
print(f"순서: {list(d.keys())}")             # ['c', 'a', 'b']

# (옛날 Python 3.6 이전엔 무작위 순서였음)


print()
print("=" * 50)
print("8. 활용 — 단어 빈도수 세기")
print("=" * 50)

text = "the quick brown fox jumps over the lazy dog the fox"
words = text.split()
freq = {}
for w in words:
    freq[w] = freq.get(w, 0) + 1

# 빈도 높은 순으로 정렬
for word, count in sorted(freq.items(), key=lambda x: -x[1]):
    print(f"  {word}: {count}")
