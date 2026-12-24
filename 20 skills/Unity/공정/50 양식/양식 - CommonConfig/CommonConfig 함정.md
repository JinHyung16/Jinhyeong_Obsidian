---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# CommonConfig 함정

상위: [양식 - CommonConfig](양식%20-%20CommonConfig.md)

| 증상 | 원인 |
|---|---|
| 해상도를 바꿨는데 일부 화면만 따라옴 | 창마다 `CanvasScaler` 값을 따로 둠. `UI.ReferenceResolution` 한 곳 |
| 새 게임인데 옛 게임 스폰 수로 돈다 | 킷 복사 뒤 `Budget` 을 안 채움: 초기화 5단계 |
| 밸런스 수치를 고쳤는데 안 바뀜 | 데이터에 있어야 할 값이 여기 상수로도 있다. 두 곳 중 한 곳이 이긴다 |
