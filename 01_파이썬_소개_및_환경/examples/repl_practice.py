# REPL에서 흔히 해보는 표현식들을 스크립트로 모아 출력한다.
# 실제 REPL 감을 잡기 위함 — 실행 후 직접 `python` 명령으로 REPL에 들어가서
# 같은 표현식을 한 줄씩 입력해보면 더 확실하게 이해된다.
# 실행: python repl_practice.py

print("--- 산술 연산 ---")
print(1 + 2)         # 3
print(7 / 2)         # 3.5     (Python은 / 가 항상 실수 나눗셈)
print(7 // 2)        # 3       (// 가 정수 나눗셈, C/C++의 / 와 같음)
print(7 % 2)         # 1
print(2 ** 10)       # 1024    (** 가 거듭제곱 — C/C++/C#엔 없는 연산자)

print("\n--- 큰 정수 ---")
# 파이썬 int는 임의 정밀도 — overflow가 없다 (C의 long long과 다름)
print(2 ** 100)
# 1267650600228229401496703205376

print("\n--- 문자열 ---")
print("hello" + " " + "world")    # 연결
print("ab" * 3)                    # 반복: "ababab"  (* 로 문자열 곱셈 가능)
print(len("hello"))                # 5

print("\n--- 비교/논리 ---")
print(3 > 2)            # True   (대문자 T)
print(3 == 3.0)         # True   (정수와 실수 자동 비교)
print(True and False)   # False  (&& 가 아니라 and)
print(not True)         # False  (! 가 아니라 not)

print("\n--- 타입 확인 ---")
print(type(42))         # <class 'int'>
print(type(3.14))       # <class 'float'>
print(type("hi"))       # <class 'str'>
print(type(True))       # <class 'bool'>
print(type(None))       # <class 'NoneType'>  (C/C++의 NULL, C#의 null에 해당)

print("\n--- 다중 할당 ---")
# C에는 없는 매우 파이썬다운 문법
a, b = 1, 2
print(a, b)             # 1 2

# 값 교환 — 임시 변수 필요 없음
a, b = b, a
print(a, b)             # 2 1
