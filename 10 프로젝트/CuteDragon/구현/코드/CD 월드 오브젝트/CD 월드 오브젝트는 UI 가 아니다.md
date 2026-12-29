---
층: 방법
tags: [계통/월드]
상태: 확정
갱신: 미상
---

# CD 월드 오브젝트는 UI 가 아니다

상위: [[CD 월드 오브젝트]]

UI 아님.

- `Window` / `Popup` / `Panel` / `View` 는 UI 프레임워크 전용 어휘다. 월드 오브젝트 이름에 쓰지 않는다. 엔티티 하나의 화면 표현은 `~Visual` 접미를 쓴다(`EnemyVisual`, `BulletVisual`). 프리팹 에셋은 접미 없이 오브젝트 이름 그대로 둔다(`Enemy.prefab`).
- 코드 위치도 `UI/` 밖이다. 월드 오브젝트는 `Assets/Scripts/Game/World/`, 네임스페이스는 `Game.World`.
- 런타임에 `new GameObject` + `AddComponent` 로 계층을 조립하지 않는다. 프리팹을 `Instantiate` 한다. 프리팹은 `Resources/Combat/` 에 있고 런타임 로드는 `CombatPrefabs` 를 경유한다. 에디터에서 직접 편집한다 ([[CD 코드로 프리팹 조립 금지]]).
