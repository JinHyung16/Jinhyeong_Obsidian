---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# HUD 는 값만 받기

상위: [독스 - 코드로 그리는 화면](독스%20-%20코드로%20그리는%20화면.md)

HUD 는 값을 받기만 한다.

게임 모드가 밀어 넣고, HUD 는 저장했다가 그린다. HUD 가 게임을 되돌아보지 않는다.

```
GameMode  ->  SetTimeText / SetStageText / SetHealth / SetGoldText / SetPhase
HUD       ->  받은 값을 그린다. 끝
```

이러면 HUD 를 통째로 갈아도 게임 코드를 안 고친다. 반대로 HUD 가 게임 모드를 읽기 시작하면 둘이 붙어 버린다.
