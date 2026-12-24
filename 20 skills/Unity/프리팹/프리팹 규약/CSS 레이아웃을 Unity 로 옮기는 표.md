---
층: 방법
tags: [계통/프리팹]
---

# CSS 레이아웃을 Unity 로 옮기는 표

상위: [[프리팹 규약]]

HTML 디자인은 `left: 372px` 같은 절대값으로 그린다. 그 값을 옮겨 적는 것이 아니라 같은 결과를 내는 Unity 레이아웃으로 만든다.

| CSS | Unity |
|---|---|
| `display:flex; flex-direction:column` | `VerticalLayoutGroup` |
| `flex: 1` | `LayoutElement.flexibleHeight = 1` |
| `gap`, `padding` | 레이아웃 그룹의 `Spacing`, `Padding` |
| `height: 120px` | `LayoutElement.preferredHeight` |
| 내용만큼 자라는 카드 | 카드는 고정한다 [[팝업 카드 규격]]. 스크롤 `Content` 만 `ContentSizeFitter` |
| `position:absolute; inset:0` | 앵커 `(0,0)~(1,1)` + `sizeDelta 0` |
| `aspect-ratio` | `AspectRatioFitter` |
| `border-radius: Npx` | 둥근 스프라이트 + `Sliced` + 반경 사다리 [[판 반경과 선 굵기]] |
| `overflow:hidden` | `RectMask2D` |
| 화면 비율로 갈리는 크기 | 앵커를 늘려 잡는다 (`anchorMin/Max`) |

레이아웃 그룹을 쓸지 좌표로 앉힐지는 [[레이아웃과 스크롤 선택]] 이 정한다.
