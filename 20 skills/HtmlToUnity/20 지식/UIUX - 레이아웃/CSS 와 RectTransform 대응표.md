---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# CSS 와 RectTransform 대응표

상위: [UIUX - 레이아웃](UIUX%20-%20레이아웃.md)

## 요약

- CSS 레이아웃 프리미티브는 Unity 와 1:1이 아니다.
- 비슷한 것으로 대체하면 줄바꿈이 생기는 순간 어긋난다.
- 대응표를 보고, 없으면 만든다.

## 설계

| CSS | Unity 대응 | 주의 |
|---|---|---|
| `display:flex; flex-direction:row` | `HorizontalLayoutGroup` | `childForceExpandWidth` 끄고 시작 |
| `display:flex; flex-direction:column` | `VerticalLayoutGroup` | `childControlHeight` 를 쓰는 자리에서 명시 |
| `flex:1` | `LayoutElement.flexibleWidth/Height = 1` | |
| `display:grid` (칸 크기 고정) | `GridLayoutGroup` | 칸 크기가 고정일 때만 |
| `flex-wrap:wrap` + `justify-content:center` | 없다 | `GridLayoutGroup` 은 마지막 줄을 왼쪽에 붙인다 |
| `gap` | `spacing` | |
| `align-items:center` | `childAlignment` | |
| `overflow:hidden` / `clip()` | `RectMask2D` | 빠뜨리면 창 밖 요소가 보인다 |
| `border-radius` | 둥근 채움 스프라이트 + `Image.Type.Sliced` | 채움과 테두리를 같은 반경으로 |

- 대응이 없으면 그 속성 하나만 흉내 내는 최소 컴포넌트를 만들고 이름에 대상을 적는 것이 기본이다. 범용 레이아웃 시스템을 짜는 대신 이쪽을 먼저 본다.
- 사례: 줄마다 중앙 정렬하는 픽업 칩 때문에 `UIFlowLayout` 을 만들었다.
