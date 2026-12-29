---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-04
---

# CD 팝업 목록 스크롤

상위: [[CD 팝업 카드 규격]]

목록은 스크롤이 든다.

`RecyclableGrid` 와 일반 `ScrollRect` 를 가른다. 카드가 고정이면 넘치는 목록은 스크롤로 간다. `LayoutGroup` 은 `Panel` 하위 스크롤 안에만 둔다.

| 무엇 | 쓸 것 | Content |
|---|---|---|
| 같은 행이 N개 (행 컴포넌트 하나, 높이 균일) | `UI/Common/RecyclableGridScroll` 인스턴스 + `_cellPrefab` | 템플릿의 `Content` 를 그대로 둔다. `LayoutGroup`, `ContentSizeFitter` 를 붙이지 않는다. 셀 배치도 Content 높이도 `RecyclableScrollBase` 가 잡는다 |
| 저작해 둔 내용이 스크롤 (설정 행 6벌, 섹션 3개처럼 종류가 다른 것) | 일반 `ScrollRect` + `Viewport(Image+Mask)` + `Content` | `Content` 에 `VerticalLayoutGroup` + `ContentSizeFitter(PreferredSize)` |

컨테이너로 쓰려고 `RecyclableGrid` 를 꽂지 않는다. `RefreshEditorPreview` 가 에디터에서 Content 자식의 rect 를 다시 깐다. 런타임에 채우는 목록은 자식이 없어 무사하지만, 저작해 둔 자식이 있으면 그 자리에서 죽는다(설정 행이 `273.333` = 820/3, 템플릿 3열 기본값으로 뭉개진다). 저작 목록의 표본은 `SettingsPopup` 이다.

행 컴포넌트는 `IRecyclableItem` 이고 `IPoolable`, `PrefabAuto` 를 떼어 낸다. 스크롤이 수명을 쥐면 `OnDespawn` 이 영영 안 불린다. 셀에 이벤트를 물릴 때는 `-=` 뒤에 `+=` 다(재사용되므로). 목록 전체를 훑던 코드는 상태로 옮기고 `RefreshVisibleCells()` 를 부른다.

머리글도 같은 행 컴포넌트다. `RecruitRatesPopup` 의 `등급`/`확률` 머리글은 `RecruitRateRowComponent`(텍스트 둘 + 밑줄) 인스턴스 한 장이다. 뱃지 크롬만 인스턴스에서 끄고 문구는 프리팹이 든다. 스크롤 밖 고정 행이라 문구에 `LocalKey` 가 필요 없다(시트는 기획 소관, [[CD 데이터 파이프라인]]). 목록 안에 머리글을 넣어야 하면 `index == 0` 을 머리글로 쓴다.
