# 현재 실행 중인 파이썬에 대한 정보를 출력한다.
# 실행: python version_info.py

import sys      # 표준 라이브러리 모듈
import platform # 운영체제 정보 모듈

print("=" * 50)
print("파이썬 버전 정보")
print("=" * 50)

# sys.version은 사람이 읽을 수 있는 긴 문자열
print(f"버전 문자열 : {sys.version}")

# sys.version_info는 튜플 형태 — 비교에 편리함 (예: 3.10 이상인지 체크)
print(f"버전 튜플   : {sys.version_info}")
print(f"메이저      : {sys.version_info.major}")
print(f"마이너      : {sys.version_info.minor}")
print(f"패치        : {sys.version_info.micro}")

# 플랫폼 정보
print()
print("=" * 50)
print("플랫폼 정보")
print("=" * 50)
print(f"OS          : {platform.system()}")          # 'Windows', 'Linux', 'Darwin'
print(f"OS 릴리스   : {platform.release()}")
print(f"머신        : {platform.machine()}")          # 'AMD64' 등
print(f"파이썬 구현 : {platform.python_implementation()}")  # 보통 'CPython'

# 실행 파일 경로 — 어떤 파이썬이 돌고 있는지 확인할 때 유용
print()
print(f"실행 파일   : {sys.executable}")

# 모듈 검색 경로 (sys.path) — import할 때 어디서 찾는지
print()
print("모듈 검색 경로 (sys.path):")
for path in sys.path:
    print(f"  - {path}")
