---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# UIFramework 완료 체크리스트

상위: [UIFramework](UIFramework.md)

## 요약

- 기본 구조 기준 점검이다.
- 다른 구조를 골랐으면 확정표의 선택으로 바꿔 본다.

## 규칙

- [ ] 창마다 `WindowKey` 가 static 으로 선언돼 있고 경로가 실제 프리팹과 맞는다
- [ ] UI 연출(펄스·호버·상태)이 Fx 조각 + 프리팹 값으로 있고 창 코드에 연출 상수 `const` 가 없다
- [ ] 모든 창이 어느 Management 의 `AddWindows()` 에 등록돼 있다
- [ ] 창마다 `WindowType` 밴드가 정해져 있고 원본과 위·아래가 어긋나는 창은 밴드로 해결했다
- [ ] 리스트성 UI 가 전부 `PrefabAuto` 동적 생성이다 (인스펙터 하드코딩 0)
- [ ] `Release` 가 생성 지점마다 짝지어져 있고 `OnDespawn` 이 구독을 푼다
- [ ] 하위 UI 가 Manager/Management 를 직접 부르지 않는다 (Helper + event)
- [ ] #강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 플로우 diff(PD 「플로우 diff 를 프리팹 대조보다 먼저」) 통과, 원본에 없는 창이 뜨지 않는다
