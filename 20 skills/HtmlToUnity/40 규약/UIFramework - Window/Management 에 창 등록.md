---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# Management 에 창 등록

상위: [UIFramework - Window](UIFramework%20-%20Window.md)

## 요약

- Management 가 `AddWindows()` 에서 등록한다.
- 이벤트 구독은 `OnInitialize`, 해제는 `OnDispose` 에서 한다.
- `OpenWindow` 는 없다.

## 규칙

- `GetWindow(key)` 로 받아 창 자신의 `Open(...)` 을 부른다 (`window.Open(this);`).
- 다른 Management 는 `BaseManagement.Get<T>()` 로 찾는 것이 기본이다. 이유: 직접 참조를 들면 생성 순서에 묶인다.

## 설계

```csharp
public class ShopManagement : BaseManagement
{
    protected override void AddWindows()
    {
        RegisterWindow(ShopPopup.Key,        WindowType.Popup);
        RegisterWindow(LuckyDrawPopup.Key,   WindowType.Popup);
        RegisterWindow(OddsPopup.Key,        WindowType.Popup);
    }

    protected override void OnInitialize()   // 이벤트 구독은 여기서
    {
        var popup = GetWindow(ShopPopup.Key);
        popup.OnProductClicked += HandleProductClicked;
    }

    protected override void OnDispose()      // 구독 해제는 여기서
    {
        …
    }
}
```

`BaseManagement` 헬퍼는 `RegisterWindow` / `CloseWindow` / `ForceCloseWindow` / `GetWindow` / `IsWindowOpen` / `IsAnyPopupOpen` 이다.
