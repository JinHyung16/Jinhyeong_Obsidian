---
층: 방법
tags: [계통/데이터]
---

# CD DB 몬스터 표

상위: [[CD 기획 이름으로 DB 찾기]]

| 기획 | 표 | 엑셀 |
|---|---|---|
| 몬스터 목록 | `EnemyData` | `Enemy/EnemyData` |
| 병사 체력, 속도, 골드 | `EnemyStatData` | `Enemy/EnemyStatData` |
| 병사 사격 | `EnemyAttackData` | `Enemy/EnemyAttackData` |
| 병사 등장 순서 | `SoldierRosterData` | `Enemy/SoldierRosterData` |
| 병사에게 잘 듣는 스킬 갈래 | `SoldierCounterData` | `Enemy/SoldierCounterData` |
| 몬스터 색, 구역 색 그림 | `EnemyColorData`, `EnemyColorGroupData`, `EnemyColorTraitData` | `Enemy/` |
| 적 탄 등급, 모양 | `EnemyBulletGradeData`, `EnemyShotSpriteData` | `Enemy/` |
| 적 탄 공통 | `EnemyConfigData` | `Enemy/EnemyConfigData` |
| 적 특수탄(경고, 전자기, 미사일, 탄막, 장갑) | `EnemySpecialAttackData` | `Enemy/EnemySpecialAttackData` |
| 보급 상자 | `SupplySlimeConfigData` | `Enemy/SupplySlimeConfigData` |
| 돌진 병사 | `ChargeEnemyConfigData` | `Enemy/ChargeEnemyConfigData` |
| 자폭병 | `KamikazeEnemyConfigData` | `Enemy/KamikazeEnemyConfigData` |
| 폭탄병 | `BombConfigData` | `Enemy/BombConfigData` |
| 폭탄병 색별 폭탄 | `BombData` | `Enemy/BombData` |
| 탱커 색별 이동 | `EnemyColorTankMoveData` | `Enemy/` |
| 자폭병 색별 탄 방향 | `KamikazeBurstData` | `Enemy/` |
| 암살자 색별 길 | `AssassinPathData` | `Move/` |
| 상태 이상 지속 시간, 세기 (화상, 중독, 감전, 감속) | `DebuffData` | `Combat/DebuffData` |
| 몬스터 상태 면역 | `EnemyImmunityData` | `Enemy/EnemyImmunityData` |
| 적 유도탄(꺼져 있음) | `EnemyHomingMissileConfigData` | `Enemy/EnemyHomingMissileConfigData` |
| 사단장 | `EliteDivisionBossData`, `EliteDivisionBossPatternData`, `EliteDivisionBossSequenceData` | `Enemy/EliteDivisionBoss/` |
| 군단장 | `LegionBossData`, `LegionBossConfigData`, `LegionBossPatternData`, `LegionBossSequenceData`, `LegionBossBeamData`, `LegionBossMuzzleData` | `Enemy/LegionBoss/` |
| 보스 몸 공격 | `BossMoveData` | `Enemy/BossMoveData` |
| 보스 떠 있는 움직임 | `BossHoverData` | `Enemy/BossHoverData` |
| 보스 등장, 포효, 죽음 연출 | `BossPresenceVisualData` | `Enemy/BossPresenceVisualData` |
| 편대, 이동 경로 | `MoveFormationData`, `MovePathData`, `MovePathPointData`, `AssassinPathData` | `Move/` |
