---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# Window 양식

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

```
<이름>Window                      RectTransform 스트레치 · Canvas · CanvasScaler · GraphicRaycaster · <이름>Window
├─ Background                     Image 스트레치. SafeArea 밖 — 노치 영역이 게임 화면으로 비치면 안 된다
├─ SafeArea                       RectTransform 스트레치 · SafeArea(게임 쪽 스크립트, 아래 참고)
│  ├─ <고정 요소>                 개수가 고정인 것만 (탭 버튼 · 상단바 · 닫기). 앵커 패턴 4종으로
│  └─ Container                   빈 RectTransform. 조각이 풀에서 여기 붙는다
└─ Fullscreen                     (선택) 전면 연출. SafeArea 밖. 없으면 만들지 않는다
```

`[SerializeField]` 바인딩: `_windowType = Normal`, `_closeType`, `_constantDepth`(보통 0), `_hideBackground`, `_canvas` + 고정 요소.
