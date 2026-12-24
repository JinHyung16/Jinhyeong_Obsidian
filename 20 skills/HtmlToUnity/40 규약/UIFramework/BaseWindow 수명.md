---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# BaseWindow 수명

상위: [UIFramework](UIFramework.md)

## 요약

- 수명은 Open 과 Close 두 흐름이다.
- 콜백보다 먼저 켠다.

## 규칙

- 콜백보다 먼저 켠다. 이유: 창은 비활성으로 생성되어, 늦게 켜면 `onOpenBefore` 의 `VideoPlayer.Prepare()` · `StartCoroutine` 이 조용히 실패한다.
- `CloseType.Handle` 이면 `HandleCanClose()` 가 false 인 동안 닫히지 않는다 (확인창 등).
- `WindowType.HUD` 는 `Close()` 로 닫히지 않는다.
- 매 프레임 갱신은 `IWindowUpdate` 로 받는 것이 기본이다. 이유: 창마다 `Update` 를 두면 호출 순서가 Unity 에 넘어간다 (GameFramework 「Update 를 Manager 마다 갖지 않는다」와 같은 이유).
- 전투가 멈춘 동안에도 도는 연출은 `unscaledDeltaTime` 을 쓴다.

## 설계

```
Open()  → SetEnable(true) → onOpenBefore → OnOpening() → Opened → onOpenAfter
Close() → OnClosing() → SetEnable(false) → Closed
```
