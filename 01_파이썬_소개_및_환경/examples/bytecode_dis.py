# 파이썬 바이트코드를 직접 들여다보는 데모.
# C# IL을 ildasm으로 보는 것과 같은 위치의 도구.
# 실행: python bytecode_dis.py

import dis

# ---------- 1. 간단한 함수의 바이트코드 ----------
def add(a, b):
    return a + b

print("=" * 50)
print("def add(a, b): return a + b")
print("=" * 50)
dis.dis(add)
# 출력 예시 (Python 3.12 기준):
#   RESUME                   0
#   LOAD_FAST                0 (a)      ← 지역 변수 a를 스택에 push
#   LOAD_FAST                1 (b)      ← 지역 변수 b를 스택에 push
#   BINARY_OP                0 (+)      ← 스택 상위 두 값에 + 적용
#   RETURN_VALUE                        ← 결과 반환

# 비교: C# IL이라면
#   ldarg.0
#   ldarg.1
#   add
#   ret
# (구조는 똑같지만 → C#은 JIT가 네이티브로, 파이썬은 인터프리터가 해석)


# ---------- 2. 동적 타입 비용 보여주기 ----------
print()
print("=" * 50)
print("동적 타입의 함정 — 같은 함수가 여러 타입에 동작")
print("=" * 50)

print("add(1, 2)         =", add(1, 2))           # 정수 덧셈
print("add(1.5, 2.5)     =", add(1.5, 2.5))       # 실수 덧셈
print("add('hi ', 'py')  =", add("hi ", "py"))    # 문자열 연결
print("add([1], [2, 3])  =", add([1], [2, 3]))    # 리스트 연결

# ↑ 함수는 하나, 바이트코드도 하나, 그러나 실행될 때마다
# CPython이 "지금 a, b 타입이 뭐지?"를 매번 검사한 뒤 적절한 __add__를 호출.
# 이게 동적 타입 언어의 유연함이자 느림의 원인.


# ---------- 3. 컴프리헨션의 바이트코드 ----------
print()
print("=" * 50)
print("squares = [x*x for x in range(5)]")
print("=" * 50)

def make_squares():
    return [x * x for x in range(5)]

dis.dis(make_squares)
# 컴프리헨션도 결국 별도의 코드 객체 + 루프로 컴파일됨을 확인할 수 있다.


# ---------- 4. .pyc 캐시 위치 확인 ----------
print()
print("=" * 50)
print(".pyc 캐시 위치")
print("=" * 50)
import sys, os
# 이 파일 자체의 .pyc 위치
this_file = os.path.abspath(__file__)
cache_dir = os.path.join(os.path.dirname(this_file), "__pycache__")
print(f"이 스크립트 폴더의 캐시: {cache_dir}")
if os.path.exists(cache_dir):
    print("내용:")
    for f in os.listdir(cache_dir):
        size = os.path.getsize(os.path.join(cache_dir, f))
        print(f"  {f}  ({size} bytes)")
else:
    print("(__pycache__ 폴더는 모듈을 import해야 생깁니다.")
    print(" 직접 실행되는 스크립트(__main__)는 .pyc를 만들지 않음)")
