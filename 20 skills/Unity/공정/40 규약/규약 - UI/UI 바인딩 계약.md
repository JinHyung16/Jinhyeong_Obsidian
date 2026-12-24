---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# UI 바인딩 계약

상위: [규약 - UI](규약%20-%20UI.md)

"연결만 하면 되는" 상태.

클라가 로직을 만드는 동안 아트/UI 가 프리팹을 만들려면([역할 - PD](역할%20-%20PD.md) 트랙), 합류 지점이 먼저 선언돼 있어야 한다. 그 선언이 바인딩 계약이다.

```
[예시] 화면 하나의 바인딩 계약 — 트랙을 열기 전에 적는다
화면      : <이름>Window       종류: WindowType.Normal
경로 상수 : <이름>Window.PrefabPath = "UI/<경로>/<이름>Window"
노드 계층 : Window > SafeArea > Content > { Title, List, BtnClose }
컴포넌트  : Window 루트에 <이름>Window (Canvas 는 같은 노드)
필드      : TextTitle(TMP) ← Content/Title
            ListRoot(RectTransform) ← Content/List
            BtnClose(Button) ← Content/BtnClose
행 조각   : <이름>RowComponent · IListener { OnClickRow(int index) }
```

| 계약에 들어가는 것 | 왜 |
|---|---|
| 노드 이름과 계층 | 아트가 나중에 정리하며 바꾸면 바인딩이 전부 끊긴다 |
| 컴포넌트 이름 + SerializeField 필드명 | 클라가 리팩터로 필드명을 바꾸면 프리팹 참조가 끊긴다 |
| 경로 상수의 소유 클래스 | 두 곳에 같은 경로가 생기는 것을 막는다 |
| Listener 시그니처 | UI 가 위로 말하는 유일한 통로. 이게 있어야 로직 없이 골격을 만든다 |

- 기본으로 아트/UI 트랙이 스크립트 0으로 골격만 만들고, 컴포넌트는 클라가 마지막에 붙인다([역할 - 아트](역할%20-%20아트.md)).
- 계약이 정해진 뒤에는 노드 이름, 필드명 변경이 곧 계약 변경이다. 바꾸는 작업의 범위는 재바인딩까지다.
- 코드 생성 방식이라면 계약이 곧 빌더가 만드는 노드 이름 표다. 방식이 달라도 계약은 같다.
