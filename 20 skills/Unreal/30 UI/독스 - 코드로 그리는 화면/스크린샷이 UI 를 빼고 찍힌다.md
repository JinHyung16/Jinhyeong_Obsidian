---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# 스크린샷이 UI 를 빼고 찍힌다

상위: [독스 - 코드로 그리는 화면](독스%20-%20코드로%20그리는%20화면.md)

```cpp
FScreenshotRequest::RequestScreenshot(true);   // true 가 UI 포함
```

`false` 로 두면 HUD 가 빠진 그림이 나온다. HUD 가 안 뜬 것으로 오해하고 멀쩡한 코드를 뒤지게 된다.
