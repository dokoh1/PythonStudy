# 표준 라이브러리 10개 빠른 투어
# 실행: python 03_stdlib_tour.py

print("=" * 60)
print("1. os — 운영체제 관련")
print("=" * 60)

import os
print(f"현재 작업 디렉토리: {os.getcwd()}")
print(f"운영체제          : {os.name}")
print(f"환경변수 USERNAME : {os.environ.get('USERNAME', 'N/A')}")
print(f"경로 구분자       : {os.sep!r}")


print()
print("=" * 60)
print("2. sys — 인터프리터 정보")
print("=" * 60)

import sys
print(f"Python 버전 : {sys.version_info.major}.{sys.version_info.minor}")
print(f"플랫폼      : {sys.platform}")
print(f"실행 파일   : {sys.executable}")
print(f"argv        : {sys.argv}")


print()
print("=" * 60)
print("3. pathlib — 모던 경로 (os.path 대체)")
print("=" * 60)

from pathlib import Path
here = Path(__file__).parent
print(f"이 파일      : {Path(__file__).name}")
print(f"부모 디렉토리: {here}")
print(f"부모의 부모  : {here.parent}")
print(f"파일 목록    : {[p.name for p in here.iterdir()][:5]}")
print(f"경로 합성    : {here / 'subfolder' / 'file.txt'}")    # / 연산자로 합침!


print()
print("=" * 60)
print("4. datetime — 날짜·시간")
print("=" * 60)

from datetime import datetime, date, timedelta

now = datetime.now()
print(f"지금       : {now}")
print(f"포맷팅     : {now:%Y-%m-%d %H:%M:%S}")
print(f"오늘 날짜  : {date.today()}")
print(f"7일 후     : {date.today() + timedelta(days=7)}")
print(f"100시간 전 : {now - timedelta(hours=100)}")


print()
print("=" * 60)
print("5. json — JSON 처리")
print("=" * 60)

import json

data = {"name": "Claude", "age": 5, "tags": ["AI", "Python"], "active": True}

# Python → JSON 문자열
s = json.dumps(data, ensure_ascii=False, indent=2)
print(f"JSON 문자열:\n{s}")

# JSON 문자열 → Python
parsed = json.loads('{"x": 1, "y": [1,2,3]}')
print(f"\n파싱 결과: {parsed}, type = {type(parsed).__name__}")


print()
print("=" * 60)
print("6. random — 난수")
print("=" * 60)

import random
random.seed(42)        # 재현 가능한 결과를 위해

print(f"random()        : {random.random():.3f}")        # [0, 1)
print(f"randint(1, 10)  : {random.randint(1, 10)}")
print(f"uniform(0, 100) : {random.uniform(0, 100):.2f}")
print(f"choice           : {random.choice(['a', 'b', 'c'])}")
print(f"sample(5)        : {random.sample(range(20), 5)}")
items = [1, 2, 3, 4, 5]
random.shuffle(items)
print(f"shuffle          : {items}")


print()
print("=" * 60)
print("7. math — 수학 함수")
print("=" * 60)

import math
print(f"pi          : {math.pi}")
print(f"e           : {math.e}")
print(f"sqrt(2)     : {math.sqrt(2):.6f}")
print(f"sin(pi/2)   : {math.sin(math.pi / 2):.4f}")
print(f"log(100, 10): {math.log(100, 10)}")
print(f"factorial(5): {math.factorial(5)}")
print(f"gcd(12, 18) : {math.gcd(12, 18)}")
print(f"floor(3.7)  : {math.floor(3.7)}, ceil(3.2): {math.ceil(3.2)}")


print()
print("=" * 60)
print("8. collections — 특수 자료구조")
print("=" * 60)

from collections import Counter, defaultdict, deque, namedtuple

# Counter — 카운트
words = "the quick brown fox jumps over the lazy dog the fox".split()
c = Counter(words)
print(f"단어 카운트 : {c}")
print(f"상위 2개    : {c.most_common(2)}")

# defaultdict — 기본값
groups = defaultdict(list)
for word in words:
    groups[word[0]].append(word)
print(f"첫 글자 그룹: {dict(groups)}")

# deque — 양방향 큐
dq = deque([1, 2, 3])
dq.appendleft(0)
dq.append(4)
print(f"deque       : {dq}")

# namedtuple
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"namedtuple  : {p}, p.x = {p.x}")


print()
print("=" * 60)
print("9. itertools — 이터레이터 도구")
print("=" * 60)

from itertools import chain, combinations, permutations, groupby

# chain — 여러 이터러블 연결
result = list(chain([1, 2], (3, 4), "AB"))
print(f"chain         : {result}")

# combinations — 조합
result = list(combinations([1, 2, 3, 4], 2))
print(f"combinations  : {result}")

# permutations — 순열
result = list(permutations([1, 2, 3], 2))
print(f"permutations  : {result}")

# count, cycle — 무한 이터레이터 (필요시 limit)
from itertools import count, islice
result = list(islice(count(10, 2), 5))    # 10, 12, 14, 16, 18
print(f"count + slice : {result}")


print()
print("=" * 60)
print("10. functools — 함수형 도구")
print("=" * 60)

from functools import lru_cache, partial, reduce

# lru_cache — 메모이제이션
@lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(f"fib(50)       : {fib(50)}    (캐시 덕에 즉시)")
print(f"캐시 통계     : {fib.cache_info()}")

# partial — 부분 적용
def power(base, exp):
    return base ** exp

square = partial(power, exp=2)
cube = partial(power, exp=3)
print(f"square(5)     : {square(5)}")
print(f"cube(3)       : {cube(3)}")

# reduce — 누적
result = reduce(lambda a, b: a * b, [1, 2, 3, 4, 5])
print(f"reduce 곱     : {result}")    # 120
