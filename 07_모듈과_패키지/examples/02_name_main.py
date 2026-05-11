# __name__ == "__main__" 패턴 데모
# 02_imported_module.py 를 import해서 동작 차이 보기
# 실행: python 02_name_main.py

print("=" * 60)
print(f"메인 스크립트 시작. __name__ = {__name__!r}")
print("=" * 60)

# 02_imported_module 을 import 하면 그 파일의 본문 코드가 실행됨
# 그러나 본문의 if __name__ == "__main__": 블록은 안 돌아감
# (그쪽에선 __name__ == '02_imported_module' 이므로)

print("\n[02_imported_module 을 import 합니다]")
print("-" * 60)

import importlib.util, sys, os
# 숫자로 시작하는 파일명은 일반 import 안 됨 — 우회
spec = importlib.util.spec_from_file_location(
    "imported_module",
    os.path.join(os.path.dirname(__file__), "02_imported_module.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

print("-" * 60)
print()
print("이제 함수만 사용해봅니다:")
print(f"  mod.greet('Bob')    = {mod.greet('Bob')}")
print(f"  mod.add(10, 20)     = {mod.add(10, 20)}")

print()
print("=" * 60)
print("정리")
print("=" * 60)
print("""
- 02_imported_module 의 본문 print 는 실행됨 (모듈 로드 시점)
- 그러나 "이 모듈을 직접 실행" 블록은 안 나옴
  → __name__ 이 'imported_module' 이라 __main__이 아니므로

직접 실행해보려면 PowerShell에서:
  python 02_imported_module.py
이러면 if __name__ == "__main__": 블록도 실행됨
""")
