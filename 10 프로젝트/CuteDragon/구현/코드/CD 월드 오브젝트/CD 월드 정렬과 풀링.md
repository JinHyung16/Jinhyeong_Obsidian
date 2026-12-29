---
층: 방법
tags: [계통/월드]
상태: 확정
갱신: 미상
---

# CD 월드 정렬과 풀링

상위: [[CD 월드 오브젝트]]

- 정렬 순서는 프리팹에 자식 간 상대 오프셋만 담고, 기준값은 `CombatRenderer` 가 `SetSortingBase(order)` 로 넣는다.
- 정렬 레이어는 표준 열 층(`Background`, `Ground`, `VFX_Ground`, `Shadow`, `VFX_Back`, `Unit`, `VFX_Front`, `Foreground`, `VFX_Top`, `WorldUI`) 가운데 하나다. 새 파티클, 렌더러는 만들 때 층을 고르고 `Default` 에 두지 않는다. 층 배정은 [[전투 월드 정렬 레이어]].
- 탄환, 적 생성은 항상 오브젝트 풀링(`Game/Combat/Pooling/CombatPools`)이다. 반환(`Release`)을 빠뜨리면 풀이 무의미하다. 생성 지점마다 반환 지점을 짝지어 확인한다. 풀 반환 시 `Dead = true` 가 규약이다.

---
