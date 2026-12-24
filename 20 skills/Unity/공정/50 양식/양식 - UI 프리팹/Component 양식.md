---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# Component 양식

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

```
<이름>Component                   RectTransform · LayoutElement(필요 시) · <이름>Component
└─ <조각>                         Image · TMP · Button. 자식 Component 없음 (두 단계 규칙)
```

- 두 단계 규칙은 [프리팹 두 단계 계층](프리팹%20두%20단계%20계층.md)이다.
- 기본은 동적 생성 + 풀링이다. 프리팹에는 루트만 두고 같은 이름 형제를 N개 박지 않는다. 이유: 개수가 고정인 것만 창에 고정 요소로 두고 나머지는 풀에서 붙는다. 박아 둔 형제는 아래 검사가 풀 위반으로 센다.
- `Clear()` 가 값, 리스너를 전부 지운다. 스폰, 반납 훅이 필요하면 `IPoolable`
- 목록 칸이면 `IRecyclableItem` 도 구현한다 (`RecyclableScrollView`)
