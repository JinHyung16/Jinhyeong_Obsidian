---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 적을 내는 자리

상위: [[CD 전투 플로우]]

스테이지 등장은 웨이브 표가, 적 움직임은 적 표의 `MoveType` 이 맡는다. 스크립트로 적을 내는 길은 없다([[적 진입 방향]], [[적 움직임 갈래]]). 적을 내는 곳은 `ChartNodeRunner` 하나이고 노드 종류(`ChartNodeType`: `Battle`, `Meteor`, `Charge`, `EliteDivision`, `BossDivision`, `Legion`)가 길을 가른다.

| 노드 | 어디서 |
|---|---|
| `Battle`, `EliteDivision` | `ChartNodeRunner.WaveTick`. 잡몹과 사단장 도착, `VertFormation` 이 편대 자리를 준다 |
| `Meteor`, `Charge` | `MeteorZoneTick`, `VerticalCharge.Tick` |
| `BossDivision`, `Legion` | `VerticalBossFinal.Tick` |

크기는 `StagePhaseData` 가 든다. 적 체력은 노드 순번이 정한 위협 시계(`Context.Time` 시작값)로 오른다.
