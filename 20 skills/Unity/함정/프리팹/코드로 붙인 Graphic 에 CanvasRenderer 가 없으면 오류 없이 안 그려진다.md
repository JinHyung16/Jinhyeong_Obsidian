---
층: 함정
tags: [계통/프리팹, 계통/UI]
---

# 코드로 붙인 Graphic 에 CanvasRenderer 가 없으면 오류 없이 안 그려진다

상위: [[Unity 작업 함정 목록]]

## 요약

`Graphic` 이나 `MaskableGraphic` 을 상속해 만든 컴포넌트를 `AddComponent` 로 붙였는데 화면에 안 나온다. 콘솔은 조용하고 `enabled`, 색, 크기가 모두 정상이다.

`Image`, `RawImage`, `Text` 에는 `[RequireComponent(typeof(CanvasRenderer))]` 가 붙어 있지만 부모인 `Graphic` 에는 `RectTransform` 만 있다(uGUI 소스로 확인, Unity 6000.3). 직접 상속한 클래스는 `CanvasRenderer` 를 저절로 얻지 못한다.

## 막는 법

상속한 클래스에 속성을 붙인다. 붙이는 쪽마다 챙기지 않아도 된다.

```csharp
[RequireComponent(typeof(CanvasRenderer))]
public sealed class LineGraphic : MaskableGraphic
{
}
```

이미 만들어진 개체에는 속성이 거슬러 먹지 않는다. 그 개체에는 `CanvasRenderer` 를 직접 붙인다.
