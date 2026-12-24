---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# HUD 양식

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

```
<이름>Hud                         Canvas · CanvasScaler · GraphicRaycaster · <이름>Hud
└─ SafeArea                       RectTransform 스트레치 · SafeArea
   ├─ <상시 표시>                 체력·경험치 막대 · 타이머 · 라운드 배너
   └─ <월드 추적 루트>            피해 숫자 · HP바는 조각으로 풀에서
```

`_windowType = HUD`(시작 깊이 10), `_hideBackground = false`.
기본으로 `OnOpening` 에서 구독하고 `OnClose` 에서 전부 뗀다. 이유: 인게임 내내 열려 있어서 구독을 뗄 자리가 닫힘뿐이다.
