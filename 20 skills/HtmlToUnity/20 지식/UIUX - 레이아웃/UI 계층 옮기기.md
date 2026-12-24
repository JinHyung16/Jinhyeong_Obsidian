---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# UI 계층 옮기기

상위: [UIUX - 레이아웃](UIUX%20-%20레이아웃.md)

## 요약

- Window → Panel 두 단계까지만 간다.
- 원본이 `.screen > .body > 블록들` 이면 우리도 그렇게 만든다.
- 블록 높이만 실측해 넣으면 접힘/펼침이 자동으로 맞는다.

## 설계

```
XxxWindow            Canvas + Scaler + Raycaster + XxxWindow.cs
├ BG                 anchor 0,0~1,1 / sizeDelta 0
├ TopBarPanel        상단 고정
├ BodyPanel          원본 flex 컨테이너 → VerticalLayoutGroup
│  ├ AaaPanel        늘어나는 블록은 LayoutElement.flexibleHeight = 1
│  └ BbbPanel        나머지는 preferredHeight (캡처 실측값)
└ NavPanel
```

- Window 최상위 자식은 낱개 위젯이 아니라 `XxxPanel` 단위로 자르는 것이 기본이다. 원본 블록 구성이 다르면 원본 구조를 따른다.
- Window 스크립트는 패널을 프로퍼티로 노출만 한다. 로직 없음.
