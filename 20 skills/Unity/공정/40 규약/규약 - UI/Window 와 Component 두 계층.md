---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# Window 와 Component 두 계층

상위: [규약 - UI](규약%20-%20UI.md)

Window / Component 둘 (`Game_UIFramework`).

프레임워크는 두 계층만 준다. Panel 계층은 없다. 탭 내용은 "창 안의 창"이 아니라 조각 묶음이거나 별도 창이다.

| 계층 | 무엇 | Canvas | 수명 | 로드 |
|---|---|---|---|---|
| `BaseWindow` | 화면 하나. Canvas 를 가진 유일한 계층 | 있음 | 열림~닫힘 | `WindowKey` 경로로 `Resources.Load` (`WindowFactory`) |
| `BaseComponent` | 반복되는 조각 (슬롯, 행, 카드, 버튼 세트) | 없음 | 풀 반납까지 | `PrefabAuto<T>`: 동적 생성 + 풀링이 기본 |

```
[예시] 계층 그림
<이름>Window (Canvas · 상시 노출 요소 · 빈 컨테이너)
└─ <이름>Component × N   ← PrefabAuto 로 풀에서 꺼내 채운다
```

- 기본으로 Canvas 를 중첩하지 않는다. 이유: `WindowManagement` 가 중첩을 감지하면 "깊이가 적용되지 않습니다"로 경고한다.
- 탭이 여럿이면 탭마다 창을 두거나, 한 창에서 조각 묶음을 바꿔 끼운다. 어느 쪽인지 확정표 6행에 적는다.
- 목록은 `RecyclableScrollView`: 창이 `IRecyclableScrollDataSource`(`GetItemCount`, `CreateCell`)를 구현한다.
