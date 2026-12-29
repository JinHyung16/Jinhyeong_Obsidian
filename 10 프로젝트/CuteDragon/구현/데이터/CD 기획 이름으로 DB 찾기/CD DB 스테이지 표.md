---
층: 방법
tags: [계통/데이터]
---

# CD DB 스테이지 표

상위: [[CD 기획 이름으로 DB 찾기]]

| 기획 | 표 | 엑셀 |
|---|---|---|
| 스테이지 목록, 보스, 첫 클리어 보상 | `StageData` | `Stage/StageData` |
| 구역 | `ZoneData` | `Stage/ZoneData` |
| 구역마다 모습이 달라지는 병사 | `ZoneSignatureEnemyData` | `Enemy/ZoneSignatureEnemyData` |
| 교전 웨이브 | `StagePhaseData`, `StagePhaseEnemyWeightData` | `Stage/` |
| 교전 페이즈 종류 | `StagePhaseTypeData` | `Stage/StagePhaseTypeData` |
| 편대 사례 | `FormationCaseData`, `FormationCaseSlotData`, `StagePhaseFormationCaseData` | `Stage/` |
| 스테이지마다 세지는 체력, 속도, 발사 | `StageScalingConfigData` | `Stage/StageScalingConfigData` |
| 돌격 떼 | `StageChargeWaveData` | `Stage/StageChargeWaveData` |
| 운석 웨이브 | `StageMeteorWaveData` | `Stage/StageMeteorWaveData` |
| 맵 | `StageMapData`, `StageMapRegionData`, `StageMapCloudData`, `StageMapCloudLayerData` | `Stage/` |
| 스테이지마다 나오는 몬스터 색 | `StageEnemyColorData` | `Stage/StageEnemyColorData` |
| 스테이지 진행(시작, 배너, 퇴장 시간, 보스 경고) | `StageConfigData` | `Stage/StageConfigData` |
| 웨이브 규모, 간격 | `WaveConfigData` | `Stage/WaveConfigData` |
| 진형 공통, 등장 방식, 진형 유지 | `FormationConfigData` | `Stage/FormationConfigData` |
| 진형별 칸 배치 | `FormationData` | `Stage/FormationData` |
| 지형(작은 골드, 폭발물) | `TerrainConfigData` | `Stage/TerrainConfigData` |
| 스테이지 보상, 클리어 보너스 골드, 처치 골드, 운석 보너스 골드 | `StageRewardConfigData` | `Stage/StageRewardConfigData` |
| 난이도 배율 | `DifficultyData` | `Difficulty/DifficultyData` |
| 난이도 배경 색 | `DifficultyBackgroundData` | `Difficulty/DifficultyBackgroundData` |
