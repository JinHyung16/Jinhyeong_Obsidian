---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# NativePaint 그리기 세 가지

상위: [독스 - 언리얼 UI 구조](독스%20-%20언리얼%20UI%20구조.md)

```cpp
FSlateDrawElement::MakeBox(Elements, Layer, Geometry.ToPaintGeometry(Size, Transform),
    Brush, ESlateDrawEffect::None, Color);

FSlateDrawElement::MakeLines(Elements, Layer, Geometry.ToPaintGeometry(),
    Points, ESlateDrawEffect::None, Color, true, Thickness);

FSlateDrawElement::MakeText(Elements, Layer, Geometry.ToPaintGeometry(Size, Transform),
    Text, Font, ESlateDrawEffect::None, Color);
```

상자는 브러시가 필요하다. 스타일 세트를 끌어오지 않고 흰 브러시 하나를 만들어 색만 바꾸는 쪽이 간단하다.

```cpp
static const FSlateColorBrush Brush(FLinearColor::White);
```
