---
층: 방법
tags: [계통/검증]
상태: 확정
갱신: 2026-10-26
---

# CD 헤드리스 하네스로 로직 재기

상위: [[CD 검증]]

로직은 헤드리스 하네스로 잰다.

에디터에서 계산을 확인할 때 가장 빠른 방법이다 (UnityMCP `execute_code`).

```csharp
var g = new Game.Combat.CombatContext();
g.Stats = new Game.System.StatSnapshot();
g.PlayerState = new Game.Combat.PlayerState { X = 604f, Y = 1080f, Hp = 1000f, MaxHp = 1000f };
var d = new Game.Combat.DamageSystem(g);
```

이어서 적을 배치하고 `Tick` 루프를 돈다. 주의 셋.

1. `DataManager` 가 비어 있어 `GameRoot.Instance.XxxContainer` 조회가 전부 null 이라 코드의 폴백값으로 돈다. 데이터 경로를 확인하려면 컨테이너를 `LoadJson` 으로 직접 띄운다.
2. 적 HP 를 `1e9` 같은 큰 float 로 두면 정밀도에 피해량이 묻힌다. 1e4~1e6 범위를 쓴다.
3. Addressables 도 안 올라와 있어 Addressables 로 받는 스프라이트는 null 이다. 그림 개수나 스프라이트 이름을 세면 0 이 나와 오판한다. 그림은 Play 로 잰다.
