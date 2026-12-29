---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 플레이어 사격

상위: [[CD 전투 플로우]]

기본 공격과 스킬 무기는 같은 핸들러로 간다. 플레이어 발사는 `WeaponMethods.FireMethod` 에 모인다. `MethodPath` 가 핸들러(`Weapons/Methods/WeaponMethod*.cs`)를 고르고, 탄의 궤적이 시간에 따라 꺾이는 방식은 무기 스크립트(`WeaponMethodScript`)가 돈다. 표와 핸들러, 스크립트의 짝은 [[CD 플레이어 발사 방식 두 길]] 가 든다.

## 쿨다운에서 `Fire()` 까지

```
UpdatePlayerFire (dt)
    Cooldowns.Fire -= dt (공격 속도, 행동 배율 반영)
    0 이하면 → Cooldowns.Fire += Stats.FireCooldown → Fire()
    ElpisAttackData.BurstCount 가 2 이상이면 BurstGap 간격으로 이어 쏜다 (FireBurstLeft)
    TickSubs: 서브 엘피스가 제 박자로 FireSub
```

## `Fire()` 안에서

```
Fire()
    baseAngle  = 위쪽 고정
    attack     = ElpisAttack.Of(context)        엘피스의 ElpisAttackData 한 줄
    step       = ElpisAttack.Step(context)      강화 단계
    mainReq    = ElpisAttack.Request(attack, step), 피해, 관통, 폭발, 치명은 Stats 에서 더한다
    FireFrom(attack, step, mainReq, null) → WeaponMethods.FireMethod(...)
```

스킬은 `CombatSkills.Tick` 이 스킬마다 주기를 세어 그 스킬 줄의 `MethodPath`, `VisualPath` 로 같은 `FireMethod` 를 부른다. [[스킬 표와 발사체 프리셋]]

## 탄이 나간 뒤

```
UpdateProjectiles
    pr.X += pr.Vx × dt, pr.Y += pr.Vy × dt, Life 를 깎는다
    고속탄(ProjectileSweepEnabled)은 스윕으로 조각내 판정
```

아군탄은 대개 속도대로 곧게 난다. 나이 하나로 자리를 내는 항 평가기 `MoveEvaluator.Advance` 는 무기 스크립트가 낸 탄(`pr.Parametric`)만 탄다.
