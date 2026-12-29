---
층: 방법
tags: [계통/데이터]
---

# CD DB 전투 표

상위: [[CD 기획 이름으로 DB 찾기]]

| 기획 | 표 | 엑셀 |
|---|---|---|
| 전투 공통 상수, 받는 피해 | `CombatConfigData` | `Combat/CombatConfigData` |
| 전투 필드 크기, 적 수 상한, 거리 | `CombatFieldConfigData` | `Combat/CombatFieldConfigData` |
| 떨어지는 것 이름, 아이콘, 드롭률, 양 | `PickupData` (종류마다 한 줄) | `Combat/PickupData` |
| 떨어지는 것 끌림, 낙하, 줍기 | `PickupConfigData` | `Combat/PickupConfigData` |
| 부활 | `ReviveConfigData` | `Combat/ReviveConfigData` |
| 탄 높이 | `CombatBulletData` | `Combat/CombatBulletData` |
| 정화 점수 보상 배율 | `PurifyScoreTierData` | `Combat/PurifyScoreTierData` |
| 운석(이벤트 운석, 운석 웨이브), 배경 흐름 속도 | `MeteorConfigData` | `Combat/MeteorConfigData` |
| 운석 쪼개짐 | `MeteorSplitData` | `Combat/MeteorSplitData` |
| 연출 수치(흔들림, 피해 숫자, 외침, 등장 곡선 같은 스타일) | `~StyleData` | `ClientScriptableObjectData/` ([[연출 수치 표]]) |
