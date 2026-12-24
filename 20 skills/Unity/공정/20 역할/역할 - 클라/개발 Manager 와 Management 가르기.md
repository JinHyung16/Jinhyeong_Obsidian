---
분류: 역할
성격: 방향
tags:
  - devunity
  - 역할
---

# 개발 Manager 와 Management 가르기

상위: [역할 - 클라](역할%20-%20클라.md)

Manager 와 Management.

| | Manager | Management |
|---|---|---|
| 무엇 | 전역 서비스. 상태를 들고 산다 | 흐름/화면의 진행. 서비스를 쓴다 |
| 수명 | 앱 전체 | 씬/화면 |
| 예 | Pool, Loader, Audio, Save, DataRegistry | UI 창 관리, 씬 전환, 튜토리얼 진행 |

호출 방향은 한쪽이 기본이다: Management → Manager. 이유: Manager 가 Management 를 부르기 시작하면 순환이 생기고, 그때부터 초기화 순서를 못 잡는다. Manager 가 위로 알려야 하면 이벤트로 던진다.
