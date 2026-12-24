---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# UUserWidget 수명

상위: [독스 - 언리얼 UI 구조](독스%20-%20언리얼%20UI%20구조.md)

| 함수 | 언제 |
|---|---|
| `NativeConstruct` | 화면에 올라갈 때. 델리게이트를 여기서 건다 |
| `NativeTick` | 매 프레임. 크기를 여기서 안다 |
| `NativePaint` | 그릴 때. `const` 라 상태를 못 바꾼다 |
| `NativeDestruct` | 내려갈 때. 걸어 둔 델리게이트를 푼다 |

`NativeConstruct` 에서는 화면 크기를 모른다. 0 이거나 기본값이다. 크기가 필요한 일은 첫 `NativeTick` 까지 미룬다.
