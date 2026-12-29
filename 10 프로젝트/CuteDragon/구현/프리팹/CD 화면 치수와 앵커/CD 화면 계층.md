---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 화면 계층

상위: [[CD 화면 치수와 앵커]]

Window → Panel 두 단계까지만

```
XxxWindow            Canvas + CanvasScaler + GraphicRaycaster + XxxWindow.cs
├ BG                 anchor 0,0~1,1 / sizeDelta 0
├ TopBarPanel        상단 고정
├ BodyPanel          VerticalLayoutGroup
│  ├ AaaPanel        늘어나는 블록은 LayoutElement.flexibleHeight = 1
│  ├ BbbPanel        고정 블록은 LayoutElement.preferredHeight
│  └ ...
└ NavPanel           버튼 참조 모음
```

- Window 최상위 자식은 무조건 `XxxPanel` 단위로 자른다. 낱개 위젯을 루트에 직접 붙이지 않는다.
- Window 스크립트는 패널을 `[SerializeField]`로 물고 프로퍼티로 노출만 한다. 로직 없음.
- Panel은 `BasePanel : BaseComponent`, `Refresh/Show/Hide` + `SetXxx(...)` 주입 API만.
- 높이는 레이아웃 그룹에 맡긴다. 블록마다 `preferredHeight` 또는 `flexibleHeight` 만 정해두면 접힘/펼침 같은 상태 변화가 자동으로 맞는다. 절대 y 를 나열하면 상태 하나에만 맞는 화면이 된다.
