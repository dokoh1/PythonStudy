# import 4가지 형태 + 모듈 객체 검사
# 실행: python 01_import_basics.py

print("=" * 60)
print("1. 모듈 통째로 — import math")
print("=" * 60)

import math

print(f"math.sqrt(16) = {math.sqrt(16)}")
print(f"math.pi       = {math.pi}")
print(f"math.factorial(5) = {math.factorial(5)}")

# 모듈도 객체!
print(f"\ntype(math)    = {type(math)}")
print(f"math.__name__ = {math.__name__}")
print(f"math.__doc__  = {math.__doc__[:60]}...")


print()
print("=" * 60)
print("2. 일부만 — from math import sqrt, pi")
print("=" * 60)

from math import sqrt, pi

print(f"sqrt(25) = {sqrt(25)}    (math. 안 붙음)")
print(f"pi       = {pi}")


print()
print("=" * 60)
print("3. 별명 — import x as y")
print("=" * 60)

import math as m
from collections import OrderedDict as ODict

print(f"m.sqrt(36) = {m.sqrt(36)}")
print(f"ODict()    = {ODict()}    (OrderedDict의 별명)")


print()
print("=" * 60)
print("4. ❌ from x import * — 권장 안 됨")
print("=" * 60)

# 어떤 이름이 들어오는지 명확하지 않아서 권장 안 됨
# 표준 라이브러리는 __all__ 정의로 제어
import string
# 만약 from string import * 하면 string.ascii_lowercase 같은 게 다 들어옴
print("  → 이름 충돌 가능. 사용 자제 (특히 큰 프로젝트)")


print()
print("=" * 60)
print("5. 모듈 객체의 속성 둘러보기")
print("=" * 60)

import math

# dir() 로 모듈 안의 모든 이름
names = [n for n in dir(math) if not n.startswith("_")]
print(f"math 안의 공개 이름 (앞 15개):")
for n in names[:15]:
    print(f"  - {n}")
print(f"  ... 총 {len(names)}개")


print()
print("=" * 60)
print("6. 모듈은 한 번만 실행됨 — 캐시")
print("=" * 60)

# 같은 모듈을 또 import 해도 두 번 실행 안 됨
import math
import math
import math

# sys.modules 에 캐시됨
import sys
print(f"sys.modules['math']    = {sys.modules['math']}")
print(f"sys.modules['math'] is math → {sys.modules['math'] is math}")

# 캐시된 모듈 강제 reload (드물게 필요)
# import importlib
# importlib.reload(math)


print()
print("=" * 60)
print("7. 표준 라이브러리 위치 확인")
print("=" * 60)

import math, json, os
# C 확장 모듈은 .py 파일이 없을 수 있음
print(f"json.__file__ = {json.__file__}")
print(f"os.__file__   = {os.__file__}")
# math는 보통 C로 짜여 있어 __file__ 없거나 .pyd
try:
    print(f"math.__file__ = {math.__file__}")
except AttributeError:
    print("math는 빌트인 C 모듈 (파일 없음)")
