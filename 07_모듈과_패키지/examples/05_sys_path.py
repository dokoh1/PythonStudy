# sys.path — 모듈 검색 경로
# 실행: python 05_sys_path.py

import sys
import os

print("=" * 60)
print("1. 현재 sys.path — Python이 import할 때 뒤지는 곳들")
print("=" * 60)

for i, p in enumerate(sys.path):
    label = "(빈 = 현재 디렉토리)" if p == "" else ""
    print(f"  [{i}] {p}  {label}")


print()
print("=" * 60)
print("2. 우선순위 — 앞에 있는 게 먼저 검색됨")
print("=" * 60)

print("""
검색 순서:
  1. sys.path[0] — 스크립트 파일이 있는 디렉토리 (또는 빈 문자열=cwd)
  2. PYTHONPATH 환경변수 경로들
  3. 기본 표준 라이브러리 디렉토리
  4. site-packages (가상환경의 패키지)
""")

# 환경변수 PYTHONPATH 확인
pp = os.environ.get("PYTHONPATH", "")
display = repr(pp) if pp else "(설정 안 됨)"
print(f"PYTHONPATH 환경변수: {display}")


print()
print("=" * 60)
print("3. 임시로 경로 추가 — sys.path.insert(0, ...)")
print("=" * 60)

# 임의로 경로 하나 추가하는 시뮬레이션
custom_path = r"D:\my_custom_libs"
sys.path.insert(0, custom_path)
print(f"맨 앞에 추가: {sys.path[0]}")

# 다시 제거 (정리)
sys.path.pop(0)
print("→ 추가 후 즉시 제거")

# 실전에선 sys.path를 직접 수정하기보단 가상환경/PYTHONPATH 활용 권장


print()
print("=" * 60)
print("4. 표준 라이브러리 위치 vs site-packages 위치")
print("=" * 60)

import json, math       # 표준 라이브러리

print(f"json (표준)      : {json.__file__}")

# pip로 깐 패키지가 site-packages 에 있음
# 우리 venv엔 아직 외부 패키지 없을 수도 있음
try:
    import requests
    print(f"requests (외부)  : {requests.__file__}")
except ImportError:
    print(f"requests 패키지는 설치 안 됨 (pip install requests 로 깔 수 있음)")


print()
print("=" * 60)
print("5. 모든 로드된 모듈 — sys.modules")
print("=" * 60)

print(f"현재 메모리에 로드된 모듈 수: {len(sys.modules)}")

# 처음 몇 개만 출력
for name in list(sys.modules.keys())[:10]:
    print(f"  - {name}")
print("  ... (이하 생략)")


print()
print("=" * 60)
print("6. ⚠️ 흔한 함정 — 표준 라이브러리와 같은 이름 파일 만들지 말 것")
print("=" * 60)

print("""
예: 작업 디렉토리에 random.py 를 만들면
    → 'import random' 했을 때 표준 random 대신 내 파일이 로드됨
    → 다른 곳에서 random.choice 같은 거 호출하면 AttributeError

규칙: 표준 라이브러리/유명 패키지와 같은 파일명 만들지 말 것
  예: random.py, json.py, os.py, sys.py, math.py, email.py ...
""")
