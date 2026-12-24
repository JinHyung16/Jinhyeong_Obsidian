---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# ChickenHero 지금 코드

상위: [[ChickenHero 기획]]

2026-12-17 읽음. 아래는 옛 1.x 게임이고 2026-12-24 Dev2 에서 화면 4개, 프리팹, 코드, Nakama 패키지까지 모두 지웠다. 다시 볼 일이 있으면 `Dev1` 또는 `main`(커밋 6d8ac44)에 그대로 있다.

| 쓸 것 | 자리 (`<프로젝트>/Assets/`) |
|---|---|
| 알 투사체와 풀 | `Scripts/InGame/Egg/`, `Scripts/InGame/Player/PlayerInputController.cs` |
| 적과 스폰 풀 | `Scripts/InGame/Enemies/`, `Scripts/Manager/EnemySpawnManager.cs` |
| 카드 뽑기 | `Scripts/InGame/Card/` |
| 상점, 저장, CSV | `Scripts/InGame/UI/ShopPanel.cs`, `Scripts/Manager/DataManager.cs`, `Resources/CSVData/`(2026-12-24 삭제) |

고칠 것:

- 판 끝 골드가 `(score % 10) * curStage` 라서 점수가 10의 배수면 0 골드다 (`SingleplayPresenter`)
- `ShopPanel.PowerUp` 이 다음 단계 값을 차감한다
- 사격이 화면 터치 방식이다. 자동 사격으로 바꾼다
