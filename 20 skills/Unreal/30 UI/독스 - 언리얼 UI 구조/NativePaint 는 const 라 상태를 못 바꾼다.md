---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# NativePaint 는 const 라 상태를 못 바꾼다

상위: [독스 - 언리얼 UI 구조](독스%20-%20언리얼%20UI%20구조.md)

그리는 김에 무엇을 계산해 저장할 수 없다. 계산은 입력이나 `NativeTick` 에서 하고, 그리기는 읽기만 한다.
