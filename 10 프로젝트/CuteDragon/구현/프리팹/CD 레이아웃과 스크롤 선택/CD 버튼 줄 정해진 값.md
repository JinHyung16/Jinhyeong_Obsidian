---
층: 방법
tags: [계통/프리팹, 계통/UI]
상태: 확정
갱신: 2026-09-20
---

# CD 버튼 줄 정해진 값

상위: [[CD 레이아웃과 스크롤 선택]]

버튼 줄은 값이 정해져 있다.

`childControl` 이 켜진 부모는 매 레이아웃 패스마다 자식 `RectTransform` 크기를 덮어쓴다. 프리팹 루트의 240x70 을 읽지도 않고,
`LayoutElement` 가 없으면 preferred 가 `-1` → 0 으로 눌려 버튼이 화면에서 사라진다. 컴파일도 되고 콘솔도 조용하다.

버튼 줄의 정본 조합

```
childControlWidth = 1   childForceExpandWidth = 1     → 폭은 줄이 N등분한다
childControlHeight = 0  childForceExpandHeight = 0    → 높이는 프리팹의 70 이 그대로 산다
LayoutElement 없음
```

이 조합이면 팝업 카드 폭이 달라도 깨지지 않고, 손으로 튜닝한 폭 숫자가 생기지 않는다.
`LayoutElement` 가 남아도 되는 자리는 둘뿐이다. N등분이 목적인 위젯(탭 쌍, 단계 선택, 토글바)과
카드 자체가 `VerticalLayoutGroup` 인데 X 를 구석에 붙여야 하는 `ignoreLayout` 자리다.
`childControlHeight` 를 켜면 프리팹 크기가 죽는다. 버튼 프리팹 목록은 [[CD 공통 프리팹 재사용]] 이 든다.
