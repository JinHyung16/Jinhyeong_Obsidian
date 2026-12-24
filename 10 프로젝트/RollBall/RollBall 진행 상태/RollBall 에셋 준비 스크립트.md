---
분류: 프로젝트
성격: 독스
tags:
  - devunreal
  - 프로젝트
---

# RollBall 에셋 준비 스크립트

상위: [[RollBall 진행 상태]]

에디터에서 손으로 할 일은 없다.

표를 가져오는 것도 맵을 만드는 것도 파이썬이 한다.

```bash
UnrealEditor-Cmd.exe RollBall.uproject -run=pythonscript -script="<볼트>/90 도구/setup_assets.py"
```

두 번 돌려도 안전하다. 이미 있는 것은 건드리지 않는다.
