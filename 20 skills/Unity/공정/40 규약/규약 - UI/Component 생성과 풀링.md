---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# Component 생성과 풀링

상위: [규약 - UI](규약%20-%20UI.md)

동적 생성 + 풀링이 기본.

```csharp
[예시]
<이름>Component c = <이름>Component.Auto.CreateForUI(container);   // UI 는 CreateForUI
c.Set(data);
…
<이름>Component.Auto.Release(c);
<이름>Component.Auto.Preload(20);     // 목록이 클 때 미리
```

- 프리팹에 같은 이름 형제를 N개 박지 않고 루트 하나만 둔다. 나머지는 풀이 만든다.
- `Clear()` 로 값, 리스너를 전부 지운다. 풀에서 다시 나올 때 옛 값이 보이면 이게 빠진 것이다.
- 스폰, 반납 시점에 할 일이 있으면 `IPoolable`(`OnSpawn`, `OnDespawn`).
- 위로는 자기 인터페이스로만 말한다. 부모 창을 직접 참조하면 그 조각을 다른 화면에서 못 쓴다.
