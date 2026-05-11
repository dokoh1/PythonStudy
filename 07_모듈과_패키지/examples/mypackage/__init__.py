"""mypackage — 직접 만든 패키지.

이 파일이 있어야 디렉토리가 패키지로 인식됨.
공개 API를 여기 모아두는 게 관례.
"""

# 패키지 내부 모듈에서 자주 쓰는 함수들을 끌어올림
from .math_utils import add, subtract, multiply
from .string_utils import slugify, snake_case

# from mypackage import * 했을 때 들어올 이름들
__all__ = ["add", "subtract", "multiply", "slugify", "snake_case", "VERSION"]

VERSION = "0.1.0"

# 패키지 import 시점에 실행됨
print(f"  [mypackage v{VERSION} 로드됨]")
