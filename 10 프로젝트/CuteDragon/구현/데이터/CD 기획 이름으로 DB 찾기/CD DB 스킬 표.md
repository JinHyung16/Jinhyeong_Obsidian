---
층: 방법
tags: [계통/데이터]
---

# CD DB 스킬 표

상위: [[CD 기획 이름으로 DB 찾기]]

| 기획 | 표 | 엑셀 |
|---|---|---|
| 스킬 목록, 등급, 속성 | `SkillData` | `Skill/SkillData` |
| 스킬 기본 수치 | `SkillValueData` | `Skill/SkillValueData` |
| 스킬 레벨 비용 | `SkillLevelData` | `Skill/SkillLevelData` |
| 등급 배율 | `SkillGradeData` | `Skill/SkillGradeData` |
| 스킬 공통 상수 | `SkillConfigData` | `Skill/SkillConfigData` |
| 스킬 뽑기 | `SkillGachaConfigData`, `SkillGachaLevelRateData` | `Skill/SkillGachaConfigData`, `Shop/SkillGachaLevelRateData` |
| 스킬에 딸린 덧효과 | `SkillModuleData`, `SkillModuleValueData` | `Skill/` |
| 스킬 강화 기본 증강 | `SkillUpgradeData`, `SkillUpgradeValueData` | `Augment/` |
| 스킬 돌파 증강 | `SkillBreakthroughData`, `SkillBreakthroughValueData` | `Augment/` |
| 스킬, 탄이 날아가는 방식 | `WeaponMethod…Data` | `Weapon/Method/` (스킬은 `Method/Skill/`, 덧효과는 `Method/Skill/Module/`) |
| 스킬, 탄 그림, 이펙트 | `WeaponVisualData` | `Weapon/Visual/` |
| 전투 화면 스킬, 필살기 아이콘 | `CombatSkillData` | `Combat/CombatSkillData` |
