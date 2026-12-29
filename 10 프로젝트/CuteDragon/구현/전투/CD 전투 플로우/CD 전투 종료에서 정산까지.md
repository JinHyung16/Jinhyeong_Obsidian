---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 종료에서 정산까지

상위: [[CD 전투 플로우]]

끝나는 길이 넷이고 전부 `EndRun` 으로 모인다.

| 무엇 | 어디서 |
|---|---|
| 시간 초과 | `UpdateRunEnd`, `Context.Time >= Run.Duration` 이고 HP 가 남아 있으면 `EndRun(true)` |
| 방치 패배 | `UpdateRunEnd`, `CombatIdle.Lost` 이면 `EndRun(false)` |
| 쓰러진 뒤 부활 포기 | `GiveUpRevive` → `HandlePlayerDead` → `EndRun(false)`. 부활은 `DiamondRevive`, `AdRevive` |
| 스테이지 클리어 | `UpdateChartTimers`, `chart.StageCleared` → `EndRun(true)` |

```
EndRun
   Context.Over = true, Run.Cleared, Run.EndDelay = 1.1초
   클리어면 ChartStageExit.Begin (퇴장 연출)
   스테이지면 ChartMgr.End()
UpdateRunEnd (매 프레임)
   ChartStageExit.Tick
   EndDelay 를 깎다가 0 이 되면 Run.Finished = true → FinishRun
   기록의 서면 FinishDungeonRun
   골드, 보상 정산 → LastResult 를 채운다
CombatManagement.Update
   ctx.Over 면 배너 (스테이지 클리어, 패배)
   ctx.Run.Finished 면 ResultManagement.OpenResult() → LeaveCombat()
ResultManagement                       정산 화면. 「다시 출격」이 EnterChartSortie 를 다시 부른다
```
