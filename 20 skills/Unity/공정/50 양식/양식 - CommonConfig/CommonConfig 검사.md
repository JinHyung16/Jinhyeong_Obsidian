---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# CommonConfig 검사

상위: [양식 - CommonConfig](양식%20-%20CommonConfig.md)

설정 감사기(`audit_config.py`, `[예시]` 이 프로젝트 큐 항목 C-13)가 센다.

| 검사 | 실패 조건 |
|---|---|
| 필수 절 | `UI` `View` `Budget` `Input` `Audio` `Save` 중 없는 것 |
| 필수 키 | [CommonConfig 필수 절](CommonConfig%20필수%20절.md) 표의 키가 그 절에 없음 |
| 옛 게임 값 | 킷 복사 직후: 원본 프로젝트의 숫자가 그대로 남아 있음 (초기화 5단계 누락) |
| 흩어진 상수 | `CommonConfig` 밖 `.cs` 에 `const float/int` 가 있고 그 이름이 필수 절의 키와 같음 (두 곳에 진실) |
