---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# HUD 가 클릭을 먹으면 게임이 안 된다

상위: [독스 - 코드로 그리는 화면](독스%20-%20코드로%20그리는%20화면.md)

화면 전체를 덮는 위젯은 기본으로 마우스를 가져간다.

```cpp
SetVisibility(ESlateVisibility::HitTestInvisible);
```

반대로 메뉴는 클릭을 받아야 하므로 `Visible` 이다.
