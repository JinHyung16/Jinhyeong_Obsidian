---
층: 방법
tags: [계통/프리팹, 계통/UI]
상태: 확정
갱신: 2026-09-20
---

# CD 레이아웃 그룹을 쓸 때

상위: [[CD 레이아웃과 스크롤 선택]]

`childControlWidth/Height = true` 면 자식의 `sizeDelta` 를 무시하고 그룹이 크기를 정한다.
이때 `LayoutElement` 가 없으면 `preferredHeight` 가 0 으로 잡혀 납작하게 눌린다.

- 고정 크기 블록 → `LayoutElement.preferredWidth/Height`
- 남는 자리를 먹을 블록 → `flexibleWidth/Height = 1`
- 폭을 그룹에 맡길 거면 `preferredWidth`, `minWidth` 를 -1 로 비운다. 값을 주면 안 늘어난다
- `HorizontalLayoutGroup` 은 `childForceExpandWidth` 가 기본 true 다. `preferredWidth` 를 줘도 무시되고, 합이 부모 폭을 넘으면 0폭까지 눌려 버튼 판이 안 보인다(라벨만 남는다)
- `childControlHeight` 가 켜진 줄 아래 버튼은 `preferredHeight` 가 `-1` 이면 높이 0 으로 수축해 클릭 영역이 사라진다
- 레이아웃 결과를 빌드 시점에 읽어 비율을 계산하지 않는다. 레이아웃 전에는 `rect.width` 가 기본값 100 이다. 폭이 필요하면 `preferredWidth` 로 주고 `childForceExpandWidth = false` 로 고정한다
- 레이아웃 그룹 안의 테두리, 코너 틱 같은 장식은 `LayoutElement.ignoreLayout` 을 켠다. 없으면 한 줄의 한 칸으로 잡힌다

실측: `ShopPackageComponent` 를 `Content`(`VerticalLayoutGroup`, `childControlHeight=true`)
아래 넣었는데 `LayoutElement` 가 없어 높이가 236 → 36 으로 눌렸다.
