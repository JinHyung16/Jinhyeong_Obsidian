---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# UI 프리팹 양식 검사

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

양식 위반을 센다.

| 검사 | 실패 조건 |
|---|---|
| 노드 이름 | 창에 `SafeArea` 없음, Window 에 `Container` 없음, Popup 에 `Dim`, `Body` 없음 |
| SafeArea 밖 인터랙티브 | `Background`, `Dim`, `Fullscreen` 이외 노드의 Button/Toggle/InputField 가 SafeArea 밖 |
| Canvas 위치 | Component 프리팹에 Canvas 있음, 창 안에 Canvas 중첩 |
| 풀 위반 | 같은 이름 형제 ≥ 2 (조각을 박아 둔 것) |
| 로드 경로 | 창 프리팹이 `Resources` 밖에 있음 |
