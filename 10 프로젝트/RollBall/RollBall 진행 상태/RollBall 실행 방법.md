---
분류: 프로젝트
성격: 독스
tags:
  - devunreal
  - 프로젝트
---

# RollBall 실행 방법

상위: [[RollBall 진행 상태]]

## 빌드 확인

에디터를 켜지 않고 C++ 만 확인할 때 쓴다.

```bash
"C:\Program Files\Epic Games\UE_5.7\Engine\Build\BatchFiles\Build.bat" RollBallEditor Win64 Development -Project="<프로젝트>\RollBall.uproject" -WaitMutex
```

## 한 단계를 끝냈을 때

1. 이 노트의 된 것과 남은 것을 옮긴다
2. 새로 만든 기능이 다시 쓸 것이면 기초나 기능 폴더에 독스를 쓴다
3. `90 도구/sync_wiki_code.py` 로 코드 토글을 맞춘다
