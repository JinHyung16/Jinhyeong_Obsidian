---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# Window 수명과 훅

상위: [규약 - UI](규약%20-%20UI.md)

```
OpenInternal(onOpenBefore, onOpenAfter)
  └ Opening → OnOpening() → Opened → 활성화 → 관찰자 통지
Close() / ForcedClose()
  └ HandleCanClose() → BeforeClosed() → Closed → OnClose() → 비활성화
```

기본으로 아래 정해진 훅만 쓴다.

| 훅 | 여기서 하는 일 |
|---|---|
| `OnOpening()` | 데이터 읽어 UI 채우기. 채우는 곳은 여기 하나다 |
| `OnClose()` | 리스너, 구독 해제, 풀 반납(`Release`), 참조 null, `RemoveObserver` |
| `BeforeClosed()` | 닫히기 전 확인(연출 대기, 저장) |
| `HandleCanClose()` | 조건부로 닫힘을 막을 때만. `_closeType = CloseType.Handle` 인 창이 쓴다 |
| `OnOtherWindowOpened()` | 위에 다른 창이 열렸다 (타이머 정지 등) |
| `OnReOpened()` | 위 창이 닫혀 다시 보인다. 여기서 값을 새로 읽는다 |

- `Awake`/`Start` 에서 데이터를 읽지 않는 것이 기본이다. 이유: 프리팹 로드 시점과 여는 시점이 다르다.
- 프리팹의 `[SerializeField]` 는 다섯: `_windowType`, `_closeType`, `_constantDepth`, `_hideBackground`, `_canvas`.
- 매 프레임이 필요하면 `IWindowUpdate`(`OnUpdate`, `OnFixedUpdate`). 창마다 `Update()` 를 두지 않는다([열린 창만 도는 중앙 틱](열린%20창만%20도는%20중앙%20틱.md)).
- 창 상태를 밖에서 보려면 `IWindowObserver`(`OnWindowStateChanged`)를 `AddObserver` 로 걸고 `OnClose` 에서 뗀다.
