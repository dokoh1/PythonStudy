"""수학 유틸 — 단순 사칙연산 데모."""


def add(a, b):
    """두 수의 합."""
    return a + b


def subtract(a, b):
    """두 수의 차."""
    return a - b


def multiply(a, b):
    """두 수의 곱."""
    return a * b


def _internal_helper(x):
    """내부 헬퍼 — 관례적으로 _ 접두사로 비공개 표시."""
    return x * 2


if __name__ == "__main__":
    # 모듈을 직접 실행하면 간단한 자체 테스트
    print("math_utils 자체 테스트")
    assert add(2, 3) == 5
    assert subtract(10, 4) == 6
    assert multiply(3, 4) == 12
    print("✅ 모든 테스트 통과")
