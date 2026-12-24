---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# BaseManager 만들기

상위: [GameFramework - 초기화](GameFramework%20-%20초기화.md)

## 요약

- Manager 베이스는 순수 C# 이다.
- `Initialize` 와 `Dispose` 가 중복 호출을 막는다.
- Update 가 필요한 Manager 만 `IGameUpdate` 를 구현한다.

## 설계

```csharp
public abstract class BaseManager
{
    public bool IsInitialized { get; private set; }
    public void Initialize() { if (IsInitialized) return; OnInitialize(); IsInitialized = true; }
    public void Dispose()    { if (!IsInitialized) return; OnDispose();   IsInitialized = false; }
    protected virtual void OnInitialize() { }
    protected virtual void OnDispose() { }
}

public interface IGameUpdate
{
    void OnUpdate(float deltaTime);
    void OnFixedUpdate(float fixedDeltaTime);
}
```
