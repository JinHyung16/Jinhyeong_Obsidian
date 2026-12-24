---
분류: 기초
성격: 독스
tags:
  - devunreal
  - 기초
---

# 열거형 키 맵은 uint8 이어야 한다

상위: [독스 - 데이터 구조](독스%20-%20데이터%20구조.md)

`TMap<열거형, float>` 을 `UPROPERTY` 로 쓰려면 열거형이 `uint8` 을 상속해야 한다.

```cpp
UENUM(BlueprintType)
enum class ERollBallSkillStat : uint8
```

안 그러면 빌드가 아니라 UHT 가 먼저 막는다.
