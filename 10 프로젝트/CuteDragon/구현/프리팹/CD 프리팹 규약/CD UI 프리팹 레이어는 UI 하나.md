---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-09-21
---

# CD UI 프리팹 레이어는 UI 하나

상위: [[CD 프리팹 규약]]

UI 프리팹의 레이어는 `UI` 하나다.

에디터에서 손으로 만들면 부모를 따라가므로 잘 안 걸린다. `new GameObject(...)` 로 만든 계층이
위험하다. 부모를 `SetParent` 해도 레이어는 안 따라간다. 창을 저장하기 전에 전수로 먹인다.

```csharp
var ui = LayerMask.NameToLayer("UI");
foreach (var t in root.GetComponentsInChildren<Transform>(true)) t.gameObject.layer = ui;
```

확인은 런타임에 `canvas.gameObject.layer` 를 찍어 기존 창과 대조한다.
