---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# UI 프리팹 양식 함정

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

| 증상 | 원인 |
|---|---|
| 기기에서만 상단 버튼이 노치에 가림 | 고정 요소를 SafeArea 밖(루트 직속)에 만듦 |
| 배경 위아래에 검은 띠 | Background 를 SafeArea 안에 넣음 |
| 팝업이 큰 화면에서 화면만큼 커짐 | Body 를 스트레치로 둠. 중앙 고정 + 크기 고정 |
| 팝업 뒤 창이 눌림 | Dim 에 `raycastTarget` 없음 |
| 팝업 열자 뒤 창이 사라짐 | `_hideBackground` 를 켰다, 또는 `WindowType.Normal` 로 만듦 |
| 창을 열었는데 안 보임 | 프리팹이 `Resources` 밖, 또는 `BaseManagement.AddWindows()` 에 등록 안 됨 |
| 깊이가 안 먹음 | 창 안에 Canvas 가 중첩됐다 (콘솔에 경고가 있다) |
| 세로 게임인데 좌우가 좁다 | `SafeArea` 적용 변을 `All` 로 둠. 세로는 `Vertical` |
