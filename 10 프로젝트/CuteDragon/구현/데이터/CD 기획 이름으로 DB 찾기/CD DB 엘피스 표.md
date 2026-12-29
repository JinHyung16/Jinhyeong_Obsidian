---
층: 방법
tags: [계통/데이터]
---

# CD DB 엘피스 표

상위: [[CD 기획 이름으로 DB 찾기]]

| 기획 | 표 | 엑셀 |
|---|---|---|
| 엘피스 목록, 속성, 일러, 기본 공격과 필살기 이름 | `ElpisData` | `Elpis/ElpisData` |
| 엘피스 프로필(첫인상, 결핍 등) | `ElpisProfileData` | `Elpis/ElpisProfileData` |
| 별마다 붙는 유대 글 | `ElpisBondData` | `Elpis/ElpisBondData` |
| 기본 공격 | `ElpisAttackData` | `Elpis/ElpisAttackData` |
| 기본 공격 늘어난 줄 피해, 튕김 거리, 엘피스 크기, 이동, 탄 크기 | `ElpisConfigData` | `Elpis/ElpisConfigData` |
| 기준 공격력, 체력, 치명타, 회복량 | `ElpisStatConfigData` | `Elpis/ElpisStatConfigData` |
| 모집 비용, 픽업 확률, 중복 조각, 시작 엘피스, 무료 모집권 | `ElpisRecruitConfigData` | `Elpis/ElpisRecruitConfigData` |
| 필살기 게이지, 충전 시간, 보조형 반영률 | `UltimateConfigData` | `Elpis/UltimateConfigData` |
| 필살기별 수치 | `UltimateValueData` (필살기, 값 종류마다 한 줄) | `Elpis/UltimateValueData` |
| 필살기 프리팹, 피해 이름, 색 | `UltimateData` | `Elpis/UltimateData` |
| 엘피스 레벨 비용, 보너스 | `GrowthLevelData` | `Growth/GrowthLevelData` |
| 엘피스 별 보너스 | `GrowthStarData` | `Growth/GrowthStarData` |
| 별 올리는 조각 | `ElpisStarCostData` | `Elpis/ElpisStarCostData` |
| 모집에서 나오는 조각 수 | `ElpisRecruitShardData` | `Elpis/ElpisRecruitShardData` |
| 대사 | `ElpisLineData` | `Elpis/ElpisLineData` |
| 탄 유형 이름 | `ProjectileTypeData` | `Elpis/ProjectileTypeData` |
| 필살기 꼬마 용 자리 | `UltimateBabyDragonSlotData` | `Elpis/UltimateBabyDragonSlotData` |
| 속성 이름, 색 | `ElementData` | `Elpis/ElementData` |
| 상성 | `ElementMatchupData` | `Elpis/ElementMatchupData` |
| 편대(서브 크기, 따라오기, 서브 피해 몫) | `SquadConfigData` | `Elpis/SquadConfigData` |
| 전용 무기, 뽑기, 조각 | `ExclusiveWeaponData`, `ExclusiveWeaponGachaConfigData`, `ExclusiveWeaponGachaShardData` | `Elpis/` |

엘피스의 영어 이름(코드, 아트 폴더, 어드레서블 이름)은 `ElpisData.PrefabPath` 마지막 조각이다. 아우라는 `Aurelia`, 스칼렛은 `Scarlett` 처럼 한국어 발음과 철자가 갈리는 것이 있다. 아트는 `Assets/_Art/Characters/<영어 이름>/` 에 있고 일러 파일은 `<소문자 이름>_illust.png` 다(`aster_illust.png`, `celeste_illust.png`).
