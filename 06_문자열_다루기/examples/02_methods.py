# 주요 문자열 메서드 카탈로그
# 실행: python 02_methods.py

print("=" * 50)
print("1. 케이스 변환")
print("=" * 50)

s = "Hello World"
print(f"upper      : {s.upper()}")
print(f"lower      : {s.lower()}")
print(f"title      : {s.title()}")
print(f"capitalize : {s.capitalize()}")
print(f"swapcase   : {s.swapcase()}")


print()
print("=" * 50)
print("2. 양 끝 공백/문자 제거 — strip")
print("=" * 50)

s = "   Hello, World!   "
print(f"원본       : {s!r}")
print(f"strip      : {s.strip()!r}")
print(f"lstrip     : {s.lstrip()!r}")
print(f"rstrip     : {s.rstrip()!r}")

# 특정 문자 제거
url = "https://example.com/"
print(f"url        : {url!r}")
print(f"strip /    : {url.strip('/').lstrip('https:').lstrip('/')!r}")

# 더 깔끔한 패턴
print(f"removeprefix : {url.removeprefix('https://')!r}")    # 3.9+
print(f"removesuffix : {url.removesuffix('/')!r}")           # 3.9+


print()
print("=" * 50)
print("3. replace — 치환")
print("=" * 50)

s = "apple, banana, apple, cherry"
print(f"전체 : {s.replace('apple', 'mango')}")
print(f"1번만 : {s.replace('apple', 'mango', 1)}")


print()
print("=" * 50)
print("4. ⭐ split / join — 매일 씀")
print("=" * 50)

# split
csv = "apple,banana,cherry,date"
print(f"split(',')  : {csv.split(',')}")
print(f"split(',',1): {csv.split(',', 1)}")     # 최대 1번

# 공백 기준 — 연속 공백 무시
text = "hello    world  foo"
print(f"split()     : {text.split()}")           # 인자 없으면 공백·연속공백 모두

# 줄 단위
multiline = "line1\nline2\nline3"
print(f"splitlines  : {multiline.splitlines()}")

# join
parts = ["apple", "banana", "cherry"]
print(f", join     : {', '.join(parts)}")
print(f"-- join    : {'--'.join(parts)}")
print(f"공백 join  : {' '.join(parts)}")

# split + 변환 + join — 흔한 파이프라인
csv = "1, 2,  3 ,4"
nums = [int(x.strip()) for x in csv.split(",")]
print(f"파싱 결과   : {nums}, 합 = {sum(nums)}")

# 숫자 리스트 → 문자열로 join
nums = [1, 2, 3]
# ",".join(nums)  ← ❌ TypeError
joined = ",".join(str(n) for n in nums)
print(f"숫자 join   : {joined}")


print()
print("=" * 50)
print("5. find / index / count")
print("=" * 50)

s = "Hello, World! Hello, Python!"

print(f"find('World')  = {s.find('World')}")          # 7
print(f"find('xxx')    = {s.find('xxx')}")            # -1 (못 찾음)
print(f"rfind('Hello') = {s.rfind('Hello')}")         # 14 (뒤에서)
print(f"count('Hello') = {s.count('Hello')}")         # 2

try:
    s.index("xxx")                                      # 못 찾으면 ValueError
except ValueError as e:
    print(f"index('xxx') → ValueError: {e}")

# 단순 존재 확인은 in 권장
print(f"'World' in s   = {'World' in s}")


print()
print("=" * 50)
print("6. 정렬 / 패딩 (zfill, center, ljust, rjust)")
print("=" * 50)

print(f"zfill(5) : {'42'.zfill(5)}")          # '00042'
print(f"center(10) : |{'hi'.center(10)}|")    # |    hi    |
print(f"center(10,'-') : |{'hi'.center(10, '-')}|")
print(f"ljust(10,'.') : |{'hi'.ljust(10, '.')}|")
print(f"rjust(10,'.') : |{'hi'.rjust(10, '.')}|")


print()
print("=" * 50)
print("7. 곱셈 / 연결")
print("=" * 50)

print(f"'-' * 30  = {'-' * 30}")
print(f"'ab' + 'cd' = {'ab' + 'cd'}")

# 큰 문자열 만들 땐 join이 + 보다 효율적
parts = ["a"] * 10000
# bad = ""
# for p in parts: bad += p     ← 매번 새 객체 생성으로 느림
better = "".join(parts)         # 빠름


print()
print("=" * 50)
print("8. 변환 활용 — 카멜케이스 ↔ 스네이크")
print("=" * 50)

import re

def camel_to_snake(name):
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()

def snake_to_camel(name):
    parts = name.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])

print(f"  HelloWorld     → {camel_to_snake('HelloWorld')}")
print(f"  HTTPServer     → {camel_to_snake('HTTPServer')}")
print(f"  hello_world    → {snake_to_camel('hello_world')}")
print(f"  user_id_token  → {snake_to_camel('user_id_token')}")
