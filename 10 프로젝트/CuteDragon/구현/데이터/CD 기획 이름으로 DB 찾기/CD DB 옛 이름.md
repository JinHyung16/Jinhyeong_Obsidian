---
층: 방법
tags: [계통/데이터]
---

# CD DB 옛 이름

상위: [[CD 기획 이름으로 DB 찾기]]

예전 결정 낱장에는 옛 표 이름이 남아 있다. 읽을 때 이 표로 바꿔 읽는다.

| 옛 이름 | 지금 이름 |
|---|---|
| `Dna…` | `Bloodline…` |
| `LegionBossCombat…` | `LegionBoss…` |
| `Elite…` | `EliteDivisionBoss…` |
| `StageFinalBoss…`, `Guardian…Pattern`, `DivisionBoss…` | 지웠다. 기획에 사단장만 남아 `EliteDivisionBoss…` 가 든다 |
| `Pet…`, `Spirit…`, `GradeData` | 지웠다. 정령 표가 없다 |
| `SkillUnlock…` | `SkillBreakthrough…` |
| `AugmentAwakenData`, `AttackAugmentExcludeData`, `SupplyCardCountWeightData`, `ElpisCategoryData` | 지웠다. 보급 카드 장수는 `AugmentConfigData` 의 `SupplyCountWeight…` 다 |
| `Mode…` | `Difficulty…` |
| `ChapterData` | `ZoneData` |
| `SkillCardLevelData` | `SkillLevelData` |
| `MobRosterData` | `SoldierRosterData` |
| `ChartConfigData`, `ChartPlayerConfigData`, `ChartScreenConfigData`, `ChartBulletData` | `CombatRunConfigData`, `CombatElpisConfigData`, `CombatScreenConfigData`, `CombatBulletData` (앞의 둘은 아래 줄로 다시 나뉘었다) |
| `ChartStageConfigData`, `ChartNodeTypeData` | `StageScalingConfigData`, `StagePhaseTypeData` |
| `ArenaConfigData`, `ArenaPickupKindData` | `CombatFieldConfigData`, `PickupData` |
| `VerticalConfigData`, `SplitData` | `MeteorConfigData`, `MeteorSplitData` |
| `CombatRunConfigData` | `PickupConfigData`. 드롭률과 양은 `PickupData` 줄, 클리어 골드는 `StageRewardConfigData`, 목숨은 지웠다, 층과 위협 시계는 `StageScalingConfigData` |
| `CombatElpisConfigData` | 나뉘었다. 엘피스 크기, 이동은 `ElpisConfigData`, 퇴장 연출은 `StageConfigData`, 유도탄은 `EnemyHomingMissileConfigData`, 충돌 검사 칸은 `ConstantData` |
| `EconomyConfigData` | `WingConfigData`, `AccountConfigData`, `IdleRewardConfigData` |
| `CombatScreenConfigData` 와 설정 표의 연출 수치(피해 숫자, 외침, 기울기, 등장 곡선, 퇴장, 코인 물리, 배경, 카메라) | 표가 아니라 `ClientScriptableObjectData/` 의 스타일 표(`CombatMotionStyleData` 등, [[연출 수치 표]]) |
| `SystemUnlockConfigData` | `ElpisRecruitConfigData.FreeRecruitGrant` |
| `ElpisConfigData` 의 모집, 능력치, `Ultimate…` 컬럼 | `ElpisRecruitConfigData`, `ElpisStatConfigData`, `UltimateConfigData`, `UltimateValueData`, `UltimateData` |
| `EnemyConfigData` 의 특수탄, 보급 상자 컬럼 | `EnemySpecialAttackData`, `SupplySlimeConfigData` |
| `StageScalingConfigData` 의 진행, 웨이브, 진형 컬럼 | `StageConfigData`, `WaveConfigData`, `FormationConfigData`, `FormationData` |
| `StageConfigData` 의 돌진, 운석 컬럼 | `ChargeEnemyConfigData`, `MeteorConfigData` (`WaveMeteor…`) |
| `WeaponData`, `WeaponConfig…Data`, `StageThemeData`, `SkillEffectData`, `StageFinalBossMuzzleData` | 지웠다. 옛 게임에서 넘어와 아무도 읽지 않았다 |

관련: [[CD 데이터 파이프라인]], [[CD 엑셀 시트]], [[CD 보관함 입구]]
