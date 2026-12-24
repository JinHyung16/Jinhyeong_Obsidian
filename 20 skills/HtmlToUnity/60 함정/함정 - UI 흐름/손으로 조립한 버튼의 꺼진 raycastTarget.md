---
분류: 함정
성격: 방향
tags:
  - htmltounity
  - 함정
---

# 손으로 조립한 버튼의 꺼진 raycastTarget

상위: [함정 - UI 흐름](함정%20-%20UI%20흐름.md)

옛 번호: #148, 파트: Transfer_Artist, Transfer_Programmer
- 증상: 버튼 여럿이 먹통인데 모든 검사가 통과한다.
- 원인: 손으로 조립한 이미지의 `raycastTarget` 이 꺼져 포인터를 받지 않았다.
- 방향: 기본으로 `raycastTarget = true` 를 켜는 조립 함수 하나로만 버튼을 만든다. 프리팹 속성 검사와 재생 포인터 검사를 둘 다 두는 편이 낫다. 편집 모드 레이캐스트는 캔버스가 그려지지 않아 판정에 쓰지 않는다.
- 관련: [원칙 R7](HtmlToUnity%20원칙.md#R7), [UIFramework](UIFramework.md)
