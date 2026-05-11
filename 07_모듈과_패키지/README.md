# 07. 모듈과 패키지

## 🎯 이 챕터에서 배우는 것
- `import` 문 4가지 형태
- **모듈 = .py 파일** — 모듈도 객체
- ⭐ **`if __name__ == "__main__":`** 패턴 — 드디어 정체 밝힘
- 표준 라이브러리 빠른 투어 (10개 핵심 모듈)
- 패키지 직접 만들기 (`__init__.py`)
- 모듈 검색 경로 (`sys.path`)
- `pip` 실전 — 설치/제거/freeze

---

## 1. import 4가지 형태

```python
# (1) 모듈 통째로
import math
math.sqrt(16)                # 4.0

# (2) 모듈에서 일부만 가져오기
from math import sqrt, pi
sqrt(16)                      # 4.0  (math. 안 붙임)

# (3) 별명 (alias)
import numpy as np
import pandas as pd
from collections import defaultdict as ddict

# (4) 전체 — 권장하지 않음
from math import *           # ❌ 어떤 이름이 들어왔는지 불명확
```

### C/C++/C# 대응
| Python | C/C++ | C# |
|---|---|---|
| `import math` | `#include <math.h>` | `using System.Math;` |
| `from math import sqrt` | (없음 — using으로 함수 단위 import 못함) | (정적 import: `using static System.Math;`) |
| `import x as y` | (없음) | `using y = x;` |

---

## 2. 모듈의 정체 — `.py` 파일

```
mymath.py           ← 이 파일이 곧 'mymath' 모듈
└─ def add(a, b): ...
└─ PI = 3.14159
└─ class Calc: ...
```

**`import mymath`** 하면:
1. Python이 `mymath.py` 를 찾음
2. 파일 내용을 위에서 아래로 실행 (한 번만)
3. 거기서 정의된 모든 이름이 `mymath`라는 **모듈 객체**의 속성이 됨
4. 같은 모듈을 또 `import` 해도 **이미 실행된 모듈 객체를 재사용**

```python
import mymath
print(mymath.add(2, 3))      # 5
print(mymath.PI)             # 3.14159
print(type(mymath))          # <class 'module'>
print(mymath.__name__)       # 'mymath'
print(mymath.__file__)       # 모듈의 파일 경로
```

> 💡 모듈도 **객체**. `dir(math)` 로 모든 이름 볼 수 있음.

---

## 3. ⭐ `if __name__ == "__main__":` — 정체 밝힘

```python
# script.py
def helper():
    return 42

if __name__ == "__main__":
    print("직접 실행됨")
    print(helper())
```

### `__name__` 변수의 정체
- **모듈을 직접 실행**할 때: `__name__ == "__main__"`
- **다른 데서 import 됐을 때**: `__name__ == "모듈이름"`

```powershell
# 직접 실행
python script.py
# → "직접 실행됨" 출력

# 다른 파일에서 import
python -c "import script"
# → "직접 실행됨" 출력 안 됨 (__name__ == "script" 이므로)
```

### 왜 필요한가?
모듈을 두 가지로 쓸 수 있게 함:
1. **import해서 함수 재사용**할 때 — 모듈 본문 코드 안 돌아감
2. **직접 실행**할 때 — 본문 코드(테스트, CLI 진입점 등) 돌아감

이거 없으면 `import script` 했을 때 의도치 않게 코드가 실행됨.

---

## 4. 표준 라이브러리 — 핵심 10개

설치 없이 `import`만 하면 되는 모듈들.

| 모듈 | 용도 |
|---|---|
| `os` | 파일/폴더, 환경변수, 프로세스 |
| `sys` | 인터프리터 정보, argv, stdout |
| `pathlib` | 모던 경로 다루기 (`os.path` 대체) |
| `datetime` | 날짜·시간 |
| `json` | JSON 파싱·생성 |
| `re` | 정규식 |
| `random` | 난수 |
| `math` | 수학 함수 |
| `collections` | 특수 자료구조 (`Counter`, `deque`, `defaultdict`) |
| `itertools` | 이터레이터 도구 (`chain`, `combinations`, `groupby`) |

### 그 외 자주 쓰는 것
- `csv` — CSV 파일
- `urllib.request` — HTTP 요청
- `subprocess` — 외부 프로세스 실행
- `argparse` — CLI 인자 파싱
- `logging` — 로깅
- `unittest` — 테스트 (챕터 22)
- `functools` — 함수형 도구 (`lru_cache`, `partial`)

---

## 5. 패키지 — 디렉토리 단위

**패키지 = `__init__.py` 가 있는 디렉토리.**

```
mypackage/
├── __init__.py          ← 이 파일이 있어야 패키지로 인식
├── math_utils.py
├── string_utils.py
└── subpkg/
    ├── __init__.py
    └── advanced.py
```

### import 방법
```python
import mypackage.math_utils
mypackage.math_utils.add(1, 2)

from mypackage import math_utils
math_utils.add(1, 2)

from mypackage.math_utils import add
add(1, 2)

from mypackage.subpkg.advanced import something
```

### `__init__.py` 가 하는 일
- **빈 파일이어도 OK** — "이 디렉토리는 패키지다" 표시
- 코드 넣으면 패키지 import 시 실행됨
- 보통 패키지의 **공개 API**를 모아둠:
  ```python
  # mypackage/__init__.py
  from .math_utils import add, subtract
  from .string_utils import slugify
  __all__ = ["add", "subtract", "slugify"]
  ```
  → 사용자는 `from mypackage import add` 로 바로 접근

### 상대 import (패키지 내부에서만)
```python
# mypackage/subpkg/advanced.py
from . import other_module          # 같은 패키지의 다른 모듈
from .. import math_utils            # 상위 패키지
from ..math_utils import add         # 상위의 특정 함수
```

> ⚠️ 상대 import는 **패키지 안에서만** 작동. 스크립트로 직접 실행하면 에러.

---

## 6. 모듈 검색 경로 — `sys.path`

`import xxx` 했을 때 Python이 찾는 순서:

```
1. sys.path 의 디렉토리들을 순서대로 뒤짐
   ├─ 현재 스크립트의 디렉토리 (또는 작업 디렉토리)
   ├─ PYTHONPATH 환경변수의 경로들
   ├─ 표준 라이브러리 디렉토리
   └─ site-packages (pip로 설치한 패키지)
2. 첫 번째로 찾은 걸 사용
3. 못 찾으면 ModuleNotFoundError
```

### 확인
```python
import sys
for p in sys.path:
    print(p)
```

### 임시로 경로 추가
```python
import sys
sys.path.insert(0, "/some/custom/path")
import my_module                    # 그 경로에서 찾음
```

> 💡 **PYTHONPATH 환경변수**로 영구적으로 추가 가능. 단, 가상환경 쓰는 게 더 깔끔.

---

## 7. `pip` 실전

### 설치 / 제거
```powershell
pip install requests              # 최신 버전
pip install "requests==2.32.3"    # 특정 버전
pip install "requests>=2.28,<3"   # 버전 범위
pip install --upgrade requests    # 업그레이드
pip uninstall requests            # 제거
```

### 정보 보기
```powershell
pip list                          # 설치된 패키지
pip show requests                 # 특정 패키지 정보
pip list --outdated               # 업데이트 가능한 것
```

### 의존성 파일
```powershell
pip freeze > requirements.txt     # 현재 환경 → 파일
pip install -r requirements.txt   # 파일 → 설치
```

### 어디서 받아오나?
- 기본 저장소: [PyPI (pypi.org)](https://pypi.org)
- 사내 저장소: `--index-url`, `--extra-index-url`

---

## 8. 가상환경 — 챕터 1 복습 + 한 단계 더

이미 `D:\PythonStudy\.venv\` 만들어 둠. 새 프로젝트마다 반복:

```powershell
cd D:\새프로젝트
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt   # 또는 직접 설치
```

> 자세한 건 `01_파이썬_소개_및_환경/가상환경_자세히.md` 참고.

### 다른 도구 한 줄씩
- **`uv`** — Rust로 짠 차세대. 매우 빠름. `uv pip install`, `uv venv` 형태
- **`poetry`** — `pyproject.toml` 기반. 의존성 lock 파일까지 관리
- **`conda`** — 데이터 과학 — Python뿐 아니라 C 라이브러리도 관리

지금은 표준 `venv + pip` 면 충분.

---

## 9. C/C++/C# 사용자가 자주 헷갈리는 포인트

| 헷갈림 | 진실 |
|---|---|
| `import` 가 `#include` 같은 텍스트 치환? | ❌ **모듈 실행 + 네임스페이스 객체 생성** |
| `__init__.py` 없으면 패키지 아님? | 3.3+ 부터 namespace package(없어도 됨), 그러나 **명시적으로 만드는 게 표준** |
| `from x import *` 좋아 보임 | ❌ 어떤 이름이 들어왔는지 불명확. 권장 안 됨 |
| import는 매번 실행? | ❌ 모듈은 **세션당 한 번**만 실행됨. `importlib.reload` 로 강제 다시 |
| 같은 이름의 표준 라이브러리와 내 모듈 | ❌ 충돌. 파일 이름 신중히 (예: `random.py` 만들지 말 것) |
| 다른 폴더의 .py를 import | sys.path에 그 폴더가 있어야 함 |

---

## 10. 실습 — `examples/`

| 파일 | 내용 |
|---|---|
| `01_import_basics.py` | 4가지 import 형태 + 모듈 객체 검사 |
| `02_name_main.py` + `02_imported_module.py` | `__name__ == "__main__"` 두 가지 동작 비교 |
| `03_stdlib_tour.py` | 표준 라이브러리 10개 둘러보기 |
| `mypackage/` | 직접 만든 패키지 (`__init__.py` + 모듈 2개) |
| `04_use_package.py` | 만든 패키지 사용 |
| `05_sys_path.py` | 모듈 검색 경로 탐색 |

---

## ✅ 챕터 끝낼 즈음 답할 수 있어야 함

1. `import math` 와 `from math import sqrt` 의 차이는?
2. 모듈을 import할 때 그 모듈의 코드는 언제 실행되나?
3. `__name__` 값이 `"__main__"` 일 때와 그 외의 차이는?
4. 패키지가 되려면 디렉토리에 뭐가 필요한가?
5. `from x import *` 가 권장되지 않는 이유는?
6. `sys.path` 는 어떤 역할?
7. `pip freeze > requirements.txt` 의 결과는?

---

## 다음 챕터

→ **08. 객체지향** — 본격적인 클래스, 상속, 매직 메서드
