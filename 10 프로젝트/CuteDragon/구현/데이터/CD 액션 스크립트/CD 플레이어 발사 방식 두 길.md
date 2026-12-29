---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 미상
---

# CD 플레이어 발사 방식 두 길

상위: [[CD 액션 스크립트]]

플레이어 발사 방식은 두 길이다.

아케이드 슈팅에는 발사 방식이 많이 필요하다. 그래서 기획서가 아직 안 쓰는 방식도 지우지 않고 모아 둔다. 설치형(포탑, 기뢰, 장판)은 두지 않는다([[발사 방식 보관과 이름]]). 몇 발, 퍼짐, 속도, 판정이 값으로 갈리는 방식은 표와 핸들러 C# 이 돌고, 탄이 시간에 따라 꺾이는 방식은 무기 스크립트가 돈다. 엘피스 기본 공격(`ElpisAttackData` 의 `MethodPath`, `VisualPath`)과 스킬(`SkillData`)이 표의 길을 쓴다. 발사체마다 탄이 어떻게 날아가는지의 식은 기획서 [[발사 방식]] 이 든다.

| 무엇 | 어디에 |
|---|---|
| 발사 방식 | `Weapon/Method/*.xlsx`. 파일 하나가 방식 하나다 (`Spread`, `Lance`, `Orbit`, `Skill/ChainLightning` 등) |
| 핸들러 | `Weapon/Method` 의 시트명이 고른다. `Assets/Scripts/Game/Combat/Weapons/Methods/WeaponMethod*.cs` 가 핸들러 하나씩이다 (`Straight`, `Spread`, `Homing`, `Chain`, `Lance`, `Wave`, `BeamHold`, `Boomerang`, `Clone`, `Cone`, `Diagonal`, `Drop`, `Lob`, `LockBeam`, `Orbit`, `PullBall`, `Radial`) |
| 그림 | `Weapon/Visual/*.xlsx`. `Shot`, `Beam`, `Ball`, `ChargeBall`, `Blade` 등 |
| 무기 스크립트 | `Design/Weapon/*.js`. 이름은 모양이다. 방식 표에 없는 경로는 같은 이름의 스크립트로 읽는다(`WeaponMethods.FireChildPattern`). 지금 원본은 없고 러너, 어휘, 회귀만 남아 있다 |

- 어느 핸들러냐는 xlsx 의 시트명이 정한다. `Weapon/Method/Spread.xlsx` 의 시트가 `WeaponMethodSpreadData` 라서 `WeaponMethodSpread` 가 받는다.
- 이름은 탄이 어떻게 나가는지로 짓는다. 줄임말을 쓰지 않는다. 파일 이름과 `[handler]`, `[visual]` 이 같은 낱말이라 한쪽만 바꾸면 조용히 안 불린다.
- `WeaponMove*Data` 같은 항 표를 만들지 않는다. 항을 표로 두면 표마다 복사돼 모듈이 아니게 된다.
- 기획용 문법서는 `_DataExporter/ActionScript/문법서.md` 다. 항마다 파라미터, 단위, 공식이 적혀 있다.
