---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# 언리얼 UI 입력

상위: [독스 - 언리얼 UI 구조](독스%20-%20언리얼%20UI%20구조.md)

| 함수 | 받는 것 |
|---|---|
| `NativeOnMouseButtonDown` | 누름 |
| `NativeOnMouseButtonUp` | 뗌 |
| `NativeOnMouseMove` | 움직임 |
| `NativeOnMouseWheel` | 휠 |
| `NativeOnMouseLeave` | 벗어남 |

`FReply::Handled()` 를 돌려주면 내가 먹었다는 뜻이다. `Unhandled` 면 부모로 올라간다.

끌기는 마우스를 잡아야 한다. 안 잡으면 위젯 밖으로 나가는 순간 움직임이 안 온다.

```cpp
return FReply::Handled().CaptureMouse(TakeWidget());
return FReply::Handled().ReleaseMouseCapture();
```

화면 이동은 왼쪽 버튼에 두지 않는다. 왼쪽은 고르기에 써야 한다.
