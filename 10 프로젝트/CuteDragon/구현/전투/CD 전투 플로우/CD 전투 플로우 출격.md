---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 플로우 출격

상위: [[CD 전투 플로우]]

버튼 한 번에 일어나는 일

```
LobbyWindow.IListener.OnClickSortie → LobbyManagement.Sortie
  → CombatMgr.EnterChartSortie()
       → EnterCombat(true)                  CombatContext 가 여기서 태어난다
       → ChartMgr.Build(stageId)            StagePhaseData 페이즈로 웨이브 목록을 짠다
       → ChartNodeRunner.Begin(context)     chart.On, 첫 화면 고정, StageStartT
       → CombatAugments.Begin
  → CombatManagement.EnterCombat()
       → 로딩 화면 → BeginCombat
            → LobbyManagement.CloseLobbyContents()   로비 계열 창을 전부 닫는다
            → CombatWindow 를 열고 렌더링을 시작한다
```

들어가는 문이 넷이고 전부 `EnterCombat` 을 거친다.

| 진입 | 부르는 곳 | 하는 일 |
|---|---|---|
| 정규 출격 | `LobbyManagement`, `ResultManagement`(연속 출격) → `EnterChartSortie` | 필드 월드까지 세운다 |
| 웨이브 입장 | `ChartNodeRunner.TickStage` → `SetupEncounter` | 이미 들어와 있다 |
| 기록의 서 | `DungeonManagement` → `EnterChallengeRun` | `ChartMgr.BuildBossOnly` + `DungeonChallenge.Begin`, 난이도 쉬움 |
| 샌드박스 | `EffectSandbox` → `EnterSandbox` | `context.Sandbox = true`, 자동 웨이브를 끈다. [[CD 샌드박스로 스킬 연출 재기]] |

## `EnterCombat` 이 하는 일

순서가 의미를 갖는다.

| # | 무엇 | 왜 그 자리인가 |
|---|---|---|
| 1 | `MoveMotionBuilder.Warm()`, `MovePathTable.Warm()` | 항 색인이 리플렉션이라 첫 호출이 1ms. 무기 스크립트의 첫 탄에서 끊기지 않게 미리 치른다 |
| 2 | `StatMgr.Compute()` → `StatSnapshot` | 엘피스 레벨, 별, 장비, 혈통이 여기서 한 번 합산된다. 전투 중엔 이 스냅샷을 본다 |
| 3 | `new CombatContext { … }` | 플레이어를 화면 중앙에, HP 를 스냅샷에서 |
| 4 | `EnemyRules` | 난이도, 구역, 스테이지 진행 배수를 곱해 넣는다 |
| 5 | (`enterCombat`) 필드 월드 | `FieldWorld.Setup`, `ChartStageEntry.Begin`, `VerticalMeteor.Enter` |
| 6 | `Context = c` | 이 줄부터 `IsRunning` 이 참이다 |
| 7 | 스포너, 피해 시스템 생성 + 이벤트 배선 | `OnEnemyKilled`, 무적 판정, 엘피스 가중 |
| 8 | 무기 계통 `Setup(c)` | `WeaponMethods`, `CombatSkills`. 풀을 비우고 상태를 초기화 |
| 9 | 엘피스 배선 | `ElpisMgr.BeginRun`, 필살기 이벤트 |
