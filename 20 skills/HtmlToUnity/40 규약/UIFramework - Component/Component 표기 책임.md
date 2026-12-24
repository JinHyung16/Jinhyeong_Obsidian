---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# Component 표기 책임

상위: [UIFramework - Component](UIFramework%20-%20Component.md)

## 요약

- UI 는 표기만 한다.
- 기본으로 DB id 를 인스펙터에 적는 대신, Management 가 id 와 표기 정보를 `SetData(...)` 로 런타임 주입한다.
- UI 는 받은 것을 보여준다. 이유: id 가 프리팹에 박히면 데이터가 바뀔 때 프리팹을 고쳐야 한다.
