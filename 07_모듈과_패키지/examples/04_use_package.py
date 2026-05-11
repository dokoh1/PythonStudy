# 직접 만든 mypackage 사용해보기
# 실행: python 04_use_package.py

print("=" * 60)
print("1. 패키지 통째로")
print("=" * 60)

import mypackage

print(f"버전: {mypackage.VERSION}")
print(f"mypackage.add(3, 5) = {mypackage.add(3, 5)}")
print(f"mypackage.slugify('Hello World!') = {mypackage.slugify('Hello World!')}")


print()
print("=" * 60)
print("2. from import — 함수 직접")
print("=" * 60)

from mypackage import add, multiply, slugify

print(f"add(10, 20)      = {add(10, 20)}")
print(f"multiply(3, 4)   = {multiply(3, 4)}")
print(f"slugify('Hi!')   = {slugify('Hi!')}")


print()
print("=" * 60)
print("3. 하위 모듈 직접 import")
print("=" * 60)

from mypackage import math_utils, string_utils

print(f"math_utils.add(1, 2)           = {math_utils.add(1, 2)}")
print(f"string_utils.snake_case('FooBarBaz') = {string_utils.snake_case('FooBarBaz')}")

# 함수까지 한 번에
from mypackage.string_utils import snake_case
print(f"snake_case('HTTPServer')       = {snake_case('HTTPServer')}")


print()
print("=" * 60)
print("4. 패키지 객체 검사")
print("=" * 60)

print(f"type(mypackage)         = {type(mypackage)}")
print(f"mypackage.__name__       = {mypackage.__name__}")
print(f"mypackage.__file__       = {mypackage.__file__}")
print(f"mypackage.__package__    = {mypackage.__package__}")
print(f"mypackage.__all__        = {mypackage.__all__}")

# 패키지의 공개 이름들
public = [n for n in dir(mypackage) if not n.startswith("_")]
print(f"\n공개 이름: {public}")


print()
print("=" * 60)
print("5. 모듈은 한 번만 실행됨 — 확인")
print("=" * 60)

# __init__.py 의 print 문이 위에서 한 번 봤음
# 다시 import 해도 print 안 나옴
print("import mypackage 다시:")
import mypackage          # 캐시됨
import mypackage
print("  (출력 없음 — 캐시에서 불러옴)")
