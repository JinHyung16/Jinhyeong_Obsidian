---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 코드 처음 읽는 순서

상위: [[CD 전투 플로우]]

| # | 읽을 것 | 알게 되는 것 |
|---|---|---|
| 1 | `CombatContext.cs` | 전투가 무엇을 상태로 들고 있나 |
| 2 | `CombatManager.EnterCombat` | 한 판이 어떻게 세워지나 |
| 3 | `CombatManager.UpdateCombat` | 한 프레임에 무엇이 어느 순서로 도나 |
| 4 | `ChartNodeRunner` | 적이 실제로 어떻게 나오나 |
| 5 | `MoveEvaluator.Advance` + `MoveMotion.cs` | 무기 스크립트의 탄이 나이 하나로 자리를 내는 식 |
| 6 | `WeaponMethods.FireMethod` 와 `Weapons/Methods/WeaponMethod*.cs` | 발사 한 번이 핸들러를 거쳐 탄이 되는 과정 |
| 7 | `_DataExporter/ActionScript/문법서.md` | 기획이 쓰는 `.js` 문법 |
| 8 | [[CD 태그 액션 스크립트 설계]] | 왜 그렇게 만들었나 (결정 원장) |
