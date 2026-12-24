---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameFramework 완료 체크리스트

상위: [GameFramework](GameFramework.md)

## 요약

- 기본 구조 기준 점검이다.
- 다른 구조를 골랐으면 확정표의 선택으로 바꿔 본다.

## 규칙

- [ ] Manager, Management 중 `Awake` 자기초기화가 0개다 (생성은 `GameInitialize` 만)
- [ ] Manager 초기화가 Management 보다 먼저 끝난다
- [ ] Manager 마다 `Update` 를 갖지 않고 `IGameUpdate` 목록 하나가 돈다
- [ ] #강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 원본 메인 루프의 정지 게이트·dt 클램프가 옮겨졌고 원본 라인이 프로젝트 문서에 있다
- [ ] 하위 UI 가 Manager/Management 를 직접 부르지 않는다 (Helper + event 만)
- [ ] 화면 전이가 `GameFlow` 한 곳을 지난다
- [ ] #강제 [원칙 R1](HtmlToUnity%20원칙.md#R1) 첫 화면 전이 순서가 원본과 같다 (빈 화면 프레임이 없다)
