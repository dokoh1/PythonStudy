# 02_name_main.py 가 import할 모듈
# 이 파일은 직접 실행도 가능하고, 다른 파일에서 import도 가능
# 두 경우 __name__ 값이 어떻게 다른지 보여주는 데모

print(f"[모듈 본문 코드 실행]  __name__ = {__name__!r}")


def greet(name):
    """간단한 인사 함수."""
    return f"안녕, {name}!"


def add(a, b):
    """두 수 더하기."""
    return a + b


# 모듈 끝에 — main 가드
if __name__ == "__main__":
    # 직접 실행됐을 때만 이 블록이 돌아감
    print()
    print("=" * 50)
    print("이 모듈을 직접 실행")
    print("=" * 50)
    print(greet("Claude"))
    print(f"add(3, 5) = {add(3, 5)}")
else:
    print(f"  → 다른 파일에서 import 됐음. main 블록 안 돌아감.")
