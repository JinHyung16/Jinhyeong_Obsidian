---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameFlow 만들기

상위: [GameFramework](GameFramework.md)

## 요약

- 화면 전이를 여기 하나로 모으는 것이 기본이다.
- 원본의 `setScreen` 에 해당한다.
- 이유: Management 마다 흩어지면 없어야 할 창이 생겨도 못 본다 (PD 「플로우 diff 를 프리팹 대조보다 먼저」).

## 규칙

- #강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 전이 표는 `01_게임플로우.md`(학습 산출물) 그대로 만든다. 원본에 없는 전이를 넣지 않는다.

## 설계

```csharp
public class GameFlow
{
    public GameScreenType Current { get; private set; }
    public event Action<GameScreenType, GameScreenType> OnScreenChanged;

    public void ChangeScreen(GameScreenType next)
    {
        if (Current == next)
        {
            return;
        }
        var prev = Current;
        Current = next;
        OnScreenChanged?.Invoke(prev, next);      // 각 Management 가 구독해 자기 창을 열고 닫는다
    }
}
```
