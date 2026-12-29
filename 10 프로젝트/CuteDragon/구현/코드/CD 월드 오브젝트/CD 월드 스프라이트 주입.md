---
층: 방법
tags: [계통/월드]
상태: 확정
갱신: 미상
---

# CD 월드 스프라이트 주입

상위: [[CD 월드 오브젝트]]

- 프리팹에 스프라이트를 박지 않는다. 아트는 Addressables(`AtlasProvider`, `SpriteLoaders`)가 카테고리 단위로 로드, 해제하므로 Resources 프리팹이 물면 그 생명주기를 우회하고 빌드에 중복 편입된다. 프리팹은 계층, `SpriteRenderer`, 정렬 순서, 머티리얼까지만 담고, 스프라이트는 각 Visual 이 `Awake` 에서 주입한다.
- 파츠로 조립한 캐릭터 프리팹은 예외다. 프리팹이 그림 배치 자체라 스프라이트를 직접 물고, 그래서 `Resources` 가 아니라 어드레서블(`Assets/Prefabs/<분류>/<이름>.prefab`, 주소 `prefab_<경로>`)로 두고 출격 때 `CharacterLoader` 가 그 판에 쓸 것만 받는다. 어드레서블로 받는 UI 아닌 프리팹은 전부 `Assets/Prefabs/` 에 둔다. 이름과 파츠 번호는 [[CD 캐릭터 파츠 프리팹]] 이 든다. 정렬은 루트 `SortingGroup`(레이어 `Unit`) 하나에 `CharacterVisual.SetSortingBase` 가 번호를 넣는다([[캐릭터 프리팹 로딩]], [[전투 월드 정렬 레이어]]).
