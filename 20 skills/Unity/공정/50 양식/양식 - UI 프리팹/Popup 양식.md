---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# Popup 양식

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

```
<이름>Popup                       RectTransform 스트레치 · Canvas · CanvasScaler · GraphicRaycaster · <이름>Popup
├─ Dim                            Image 스트레치 · 알파 0.6~0.92 · raycastTarget=true — SafeArea 밖
└─ SafeArea                       RectTransform 스트레치 · SafeArea
   └─ Body                        RectTransform 중앙 고정 · 크기 고정. 9슬라이스 패널 스프라이트
      ├─ Title                    TMP
      ├─ Content                  빈 컨테이너
      └─ Buttons                  HorizontalLayoutGroup. 버튼은 조각으로 풀에서
```

- `_windowType = Popup`(입력을 잠가야 하면 `Modal`, 로딩, 치명적 오류는 `GlobalPopup`), `_hideBackground = false`
- Body 는 중앙 고정이 기본이다. 이유: 스트레치로 두면 큰 화면에서 팝업이 화면만큼 커진다.
- Dim 이 클릭을 먹게 둔다. 이유: 안 그러면 뒤 창이 눌린다.
- 닫힘을 막아야 하면 `_closeType = CloseType.Handle` + `HandleCanClose()`
- 결과 화면(`CLEAR!`, `GAME OVER`)도 Popup 이다. [함정 53](촬영이%20결과%20표시보다%20먼저%20일어난다.md)
