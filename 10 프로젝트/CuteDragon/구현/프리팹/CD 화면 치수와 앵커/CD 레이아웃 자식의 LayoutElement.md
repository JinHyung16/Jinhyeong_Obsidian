---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 레이아웃 자식의 LayoutElement

상위: [[CD 화면 치수와 앵커]]

레이아웃 그룹 아래 자식은 `LayoutElement` 가 있어야 한다.

`HorizontalLayoutGroup`/`VerticalLayoutGroup` 이 `childControlWidth/Height = true` 면 자식의 `sizeDelta` 를 무시하고 그룹이 크기를 정한다. 이때 `LayoutElement` 가 없으면 `preferredHeight` 가 0 으로 잡혀 납작하게 눌린다.

- 고정 크기 블록은 `LayoutElement.preferredWidth/Height` (필요하면 `minWidth/Height` 도)
- 남는 자리를 먹을 블록은 `flexibleWidth/Height = 1`
- 폭을 그룹에 맡길 거면 `preferredWidth`, `minWidth` 를 -1 로 비운다
