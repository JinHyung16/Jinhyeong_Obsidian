---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 웨이브와 스테이지 진행

상위: [[CD 전투 플로우]]

```
ChartMgr.Build(stageId)              StagePhaseData 페이즈 순서대로 웨이브 목록을 짠다
ChartNodeRunner.Begin                chart.On = true, 첫 화면 고정, chart.StageStartT
UpdateChartTimers (매 프레임)
   → ChartNodeRunner.TickStage
        StageStartT 가 0 이 되면 → StageAdvance()
        다음 노드가 없으면 chart.StageCleared = true
        있으면 배너, 간격, 등장 예약
   → 예약이 풀리면 ChartMgr.EnterNode → ChartNodeRunner.SetupEncounter
        chart.WaveActive = true, 웨이브 값을 채운다 (ChartNodeRunner.Tick 이 이 값을 보고 낸다)
   → chart.StageCleared 이면 ChartKeypoint.TryBegin, 아니면 EndRun(true)
```

웨이브 = 노드 하나다. 「스테이지 안의 웨이브 N개」가 `ChartMgr.Nodes` 목록이다. 노드의 순번이 위협 시계를 정한다. `Floor / (Floors - 1) × ThreatClockMax`(`StageScalingConfigData`)가 그 웨이브의 `Context.Time` 시작값이고, 적 체력 오름이 이 시계를 읽는다.
