---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# UIFramework

Window, Panel, Component 세 계층으로 화면을 만든다.

## 문서

- [이관 UI 폴더](이관%20UI%20폴더.md)
- [이관 창 로드 방식](이관%20창%20로드%20방식.md)
- [이관 UI 3계층](이관%20UI%203계층.md)
- [BaseWindow 수명](BaseWindow%20수명.md)
- [고정 격자 만들기](고정%20격자%20만들기.md)
- [이관 UI 입력 받기](이관%20UI%20입력%20받기.md)
- [이관 화면 맞춤](이관%20화면%20맞춤.md)
- [이관 안전 영역](이관%20안전%20영역.md)
- [모바일 UX 하한](모바일%20UX%20하한.md)
- [간격 배분 옮기기](간격%20배분%20옮기기.md)
- [이관 UI 연출](이관%20UI%20연출.md)
- [이관 스크롤 만들기](이관%20스크롤%20만들기.md)
- [원본 MVVM 옮기기](원본%20MVVM%20옮기기.md)
- [UIFramework 완료 체크리스트](UIFramework%20완료%20체크리스트.md)

## 노트 자리

- 방향 노트다. 기본값과 이유를 준다. 판단 대상이 아닌 것은 [원칙](HtmlToUnity%20원칙.md) 에만 있다.
- 상위는 [PD](PD.md) 다. 사용자는 [Transfer_Artist](Transfer_Artist.md) 와 [Transfer_Programmer](Transfer_Programmer.md) 다.
- 기본 구조는 Management 가 Window 를 등록해 쓰는 것이다. 창은 키로 식별한다. 창 아래 낱개 UI 는 풀링으로 만든다.
- 프리팹 배치·캔버스 설정은 [PrefabRule](PrefabRule.md) 이 담당한다.
- 창 등록은 [UIFramework - Window](UIFramework%20-%20Window.md), 낱개 컴포넌트는 [UIFramework - Component](UIFramework%20-%20Component.md) 에 있다.

## Window

- 창마다 `WindowKey` 를 static 으로 선언한다. 경로가 곧 식별자다.
- Management 가 `AddWindows()` 에서 등록한다.
- 창 종류는 밴드가 먼저, 같은 밴드 안은 여는 순서다.
- 원본 `z-index` 는 값이 아니라 밴드 판정 근거로 쓴다.
- 자세한 것은 [UIFramework - Window](UIFramework%20-%20Window.md) 에 있다.

## Component

- 기본은 동적 생성 + 풀링이다.
- 이유: 행 수가 데이터로 갈리고 생성·반환이 되풀이된다.
- 칸 수가 고정이고 스크롤하지 않는 판이면 [고정 격자 만들기](고정%20격자%20만들기.md)가 낫다.
- `PrefabAuto` 선언, 「안 그림」과 「안 끔」, 설계 순서는 [UIFramework - Component](UIFramework%20-%20Component.md) 에 있다.
