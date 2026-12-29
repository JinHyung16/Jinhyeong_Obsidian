---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD 엑셀 설정 표

상위: [[CD 엑셀 시트]]

한 줄짜리 `…ConfigData` 는 기획 낱장 하나의 규칙만 든다.

| 값 | 둘 자리 |
|---|---|
| 그 기획 낱장의 규칙 상수 | 그 기획 이름의 설정 표 (`ElpisRecruitConfigData` = 엘피스 얻는 법, `WingConfigData` = 날개) |
| 종류마다 다른 값(필살기별, 특수탄별, 진형별, 재화별) | 그 종류의 줄. 컬럼 이름에 종류 이름을 붙여 늘어놓지 않는다 (`UltimateValueData`, `EnemySpecialAttackData`, `FormationData`, `PickupData`) |
| 엔진, 기술 상수 | `ConstantData` |
| 다른 표에서 셀 수 있는 값, 코드 표식 | 두지 않는다 (별 상한은 `ElpisStarCostData` 마지막 줄, `NotOwned` 는 코드) |
| 한 화면 안에서 짝지어 움직이는 연출 수치 | `ClientScriptableObjectData` 표 (`~StyleData`) [[연출 수치 표]] |

- 표 이름에 든 낱말을 컬럼 이름에 또 붙이지 않는다. `SupplySlimeConfigData.EscapeSpeed` 이지 `SupplySlimeEscapeSpeed` 가 아니다.
- 같은 컬럼 이름을 두 설정 표에 두지 않는다. 다른 값이면 이름을 가른다(`MeteorWarnSeconds`, `WaveMeteorWarnSeconds`).
- 어디에 둘지 모르겠으면 [[CD 기획 이름으로 DB 찾기]] 에서 그 기획 이름의 줄을 찾는다. 없으면 새 설정 표를 만들고 그 문서에 한 줄 넣는다.

근거: [[설정 표 나누기 기준]]
