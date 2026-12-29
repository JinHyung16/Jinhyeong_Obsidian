---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 플로우 한 프레임

상위: [[CD 전투 플로우]]

틱 순서가 곧 규칙이다.

```
GameManager.Update
    dt = Time.deltaTime, 단 ConstantType.CombatMaxDeltaTime 로 클램프 (0.033)
    → 각 IGameUpdate.OnUpdate(dt)
CombatManager.OnUpdate
    Context 가 null 이거나 Run.Paused 면 여기서 끝
    → UpdateCombat(dt)
```

## `UpdateCombat` 의 실제 순서

| # | 부르는 것 | 무엇 |
|---|---|---|
| 0 | `Field.HitStopT > 0` → 즉시 return | 타격 정지. 이 프레임은 아무것도 안 돈다 |
| 1 | `ElpisMgr.TickRun`, `CombatFx.Tick`, `ElpisUltimate.TickActive`, `DivisionBossDeath.Advance`, `CombatSceneFx.Tick`, `ElpisUltimateBabyDragons.Tick` | 엘피스 게이지, 필살기, 파티클, 잔상 (연출은 항상 돈다) |
| | 아래는 `Context.Over == false` 일 때만 | |
| 2 | `UpdateRunTimer` | `Context.Time += dt` |
| 3 | 필드 계통 (`Field.On`) | `VerticalMeteor.Tick`, `FieldTerrain.RefreshNear`, `FieldTerrain.ChainTick`, `VerticalMeteor.PlayerHit` |
| 4 | 적을 내고 진행시킨다 | 기록의 서는 `DungeonChallenge.Tick`. 일반은 `FieldDirector.Tick` → `ChartNodeRunner.Tick`, 이어 `UpdateChartTimers`. 샌드박스는 건너뛴다 ([[CD 적을 내는 자리]], [[CD 웨이브와 스테이지 진행]]) |
| 5 | `DivisionBossBeams`, `DivisionBossTelegraphs`, `EnemyBulletV2`, `ExplodeEnemies`, `DamageTexts` 등 | 보스 광선, 예고, 피해 숫자 |
| 6 | `FieldPickups.Tick` | 필드 픽업, 부활 무적 시간 |
| 7 | `UpdatePlayerMove`, `FieldWorld.CamTick`, `UpdatePlayerAim` | 입력 → 좌표, 필드 카메라, 조준각 |
| 8 | `CombatSquad.Tick`, `SubAugments.Tick`, `UpdatePlayerFire` | 편대, 기본 공격 ([[CD 플레이어 사격]]) |
| | 여기부터는 `Over` 여도 돈다 | 죽은 뒤에도 탄은 날아가야 한다 |
| 9 | `CombatRevive.Tick` | 부활 |
| 10 | `UpdateWeapons` | 화상, 폭탄, 스침, `WeaponMethods.Tick`, `CombatSkills.Tick`, `SkillFields.Tick`, `CoreSetEffects.Tick` ([[CD 플레이어 사격]]) |
| 11 | `VertFormation.Tick` | 수직 편대 군무 |
| 12 | `UpdateEnemies` | 적 이동, 사격, 수명 |
| 13 | `UpdateFoeShots`, `EnemyShotBehaviors.Advance` | 적탄 |
| 14 | `UpdateProjectiles` | 아군탄 + 충돌 판정 |
| 15 | `UpdateRunEnd` | 종료 판정 ([[CD 전투 종료에서 정산까지]]) |

읽는 법 두 가지.

- 스폰이 이동보다 앞이다. 그래서 그 프레임에 나온 적도 같은 프레임에 한 번 움직인다.
- 아군탄이 적보다 뒤다. 적이 먼저 자리를 옮긴 뒤 판정하므로, 고속탄은 스윕(조각 판정)이 필요하다.

## 고정 틱

`UpdateCombat` 은 가변 `dt` 로 돌지만, 무기 스크립트 러너(`WeaponMethodScript`)는 안에서 `ConstantType.CombatPatternFixedStep` 으로 다시 쪼갠다. `_accumulator += dt` 를 모아 한 스텝씩 `Advance` 한다. 이유는 하나, 같은 스크립트가 기기마다 다른 시각에 터지면 안 되기 때문이다. `[at] 800` 이 프레임률과 무관하게 0.8초여야 한다.
