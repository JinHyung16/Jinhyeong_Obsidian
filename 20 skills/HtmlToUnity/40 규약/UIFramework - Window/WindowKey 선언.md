---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# WindowKey 선언

상위: [UIFramework - Window](UIFramework%20-%20Window.md)

## 요약

- 창마다 `WindowKey` 를 static 으로 선언한다.
- `WindowKey` 는 경로가 곧 식별자다.
- 창은 한 번 생성 후 캐시된다.

## 규칙

- 위로 올리는 것은 `event` 로만 올린다.

## 설계

```csharp
public class ModeSelectPopup : BaseWindow
{
    public static readonly WindowKey<ModeSelectPopup> Key =
        new WindowKey<ModeSelectPopup>("UI/Popup/ModeSelectPopup");   // Resources 경로

    public event Action<string> OnModeSelected;      // 위로 올리는 것은 event 로만
}
```
