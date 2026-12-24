---
분류: UI
성격: 독스
tags:
  - devunreal
  - UI
---

# 네이티브 이벤트로 C++ 구현하기

상위: [독스 - 코드로 그리는 화면](독스%20-%20코드로%20그리는%20화면.md)

네이티브 이벤트여야 C++ 가 구현할 수 있다.

`BlueprintImplementableEvent` 는 블루프린트만 구현한다. C++ HUD 를 만들려면 `BlueprintNativeEvent` 여야 한다.

```cpp
UFUNCTION(BlueprintNativeEvent, BlueprintCallable, Category = "RollBall|HUD")
void SetHealth(int32 Health, int32 MaxHealth);
```

기반 클래스의 구현은 비워 둔다. 아무것도 안 그리는 HUD 도 올바른 HUD 고, 게임 모드는 구현 여부를 확인할 필요가 없다.

블루프린트 하위 클래스는 그대로 덮어쓸 수 있다.
