---
분류: 함정
성격: 방향
tags:
  - htmltounity
  - 함정
---

# 포커스 없는 에디터 재생의 throttle

상위: [함정 - 도구 러너](함정%20-%20도구%20러너.md)

옛 번호: #156, 파트: Transfer_Programmer, PD
- 증상: 뒤에 둔 에디터 재생이 느려, 검사마다 에디터를 껐다 켜 배치로 돌리게 된다(회당 5~8분).
- 원인: `runInBackground` 가 꺼져 포커스 없는 재생이 throttle 됐다.
- 방향: 기본으로 재생 검사기가 시작할 때 `Application.runInBackground = true` 를 켠다. 「원래 느리다」를 절차로 굳히기 전에 원인부터 캔다.
- 관련: [Transfer_Programmer](Transfer_Programmer.md), [공통절차](공통절차.md)
