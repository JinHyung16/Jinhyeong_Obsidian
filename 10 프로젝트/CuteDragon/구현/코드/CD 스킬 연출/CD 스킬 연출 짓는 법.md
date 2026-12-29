---
층: 방법
tags: [계통/이펙트, 계통/연출, 계통/검증]
상태: 확정
갱신: 2026-10-31
---

# CD 스킬 연출 짓는 법

상위: [[CD 스킬 연출]]

| 자리 | 하는 일 |
|---|---|
| 새 스킬 연출 | 프리팹을 `Resources/Combat/SkillEffect/` 에 두고 시각 행 `EffectPath` 만 채운다 |
| 한 번 쏘는 연출 | `RockSpike` 를 복제하고 `TintFlowBurst` 를 `TintBurst` 로 이름 바꾼다. 재료, 칸 수, startSize(화면 폭 약 5.6 월드)를 넣는다. 반투명은 colorOverLifetime 알파로 준다 |
| 층 이름 | `TintFlow` 로 시작하면 흰색에서 스킬 색으로 흐르고, `Tint` 로만 시작하면 스킬 색 단색이다 |
| 터뜨림 층 복제 | `_hitBurstArray` 층은 방출이 꺼져 있고 `Emit` 으로만 쏜다. 복제해 일반 층으로 쓰면 방출을 켜고 loop 를 맞춘다. 타격 계는 Emission 꺼짐이 정본이다 |
| 새 선 재료 | `CopyPropertiesFromMaterial` 로 만들면 `_Rows`(줄 순환)까지 따라온다. `_Rows=1` 을 확인한다 |
| 꼬리, 월드 공간 입자 | 전투 뿌리(`SkillEffects`)가 카메라 X 를 따라 옮겨지므로 `SkillEffectVisual.FollowSpace` 가 뿌리 이동량만큼 점을 옮긴다 |
| 프리팹을 바꾼 뒤 | `EffectSandbox.Start(..., reload: true)` 로 `CombatPrefabs` 캐시를 비워야 반영된다 |
