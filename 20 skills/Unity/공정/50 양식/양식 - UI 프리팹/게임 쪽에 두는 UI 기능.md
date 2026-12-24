---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# 게임 쪽에 두는 UI 기능

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

게임 쪽에 둔다.

| 없는 것 | 어떻게 |
|---|---|
| SafeArea | 게임 쪽 스크립트 둘. `SafeArea`(붙은 RectTransform 을 맞춘다) + `SafeAreaUtil`(`Screen.safeArea` → 앵커, 변 선택 Flags). 회전, 해상도 변경 때 값이 바뀌므로 값 비교로 감시한다. 앵커를 바꾼 뒤 offset 0 리셋이 유틸 안에 있다 |
| 프리팹 빌더 | 확정표 7행이 "빌더로 굽기"면 게임 쪽 에디터 스크립트로. 루트 헬퍼를 만들어 화면마다 같은 이름, 같은 순서로 세운다 (아래) |
| Panel 계층 | 쓰지 않는다. 탭마다 창 또는 조각 묶음 |

```csharp
[예시] 게임 쪽 빌더 — 첫 줄은 항상 루트 헬퍼
RectTransform safe = MakeWindowRoot("LobbyWindow", applySide, out GameObject root, out Canvas canvas, out CanvasScaler scaler);
RectTransform body = MakePopupRoot("ConfirmPopup", applySide, dimAlpha: 0.8f, bodySize: new Vector2(560f, 320f), out root, out canvas, out scaler);
```

헬퍼가 Canvas, Scaler, Raycaster, Background/Dim, SafeArea 를 같은 이름, 같은 순서로 만든다.
기본으로 헬퍼로 세운다. 이유: 화면마다 손으로 세우면 Popup 하나 추가할 때 골격이 갈린다.
함수 하나 = 화면 하나, `Save(root, PrefabPath)` 로 끝난다. 같은 경로에 덮어써 GUID 를 유지하고, 두 번 돌려도 결과가 같게 둔다.
