---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# 양식 - CommonConfig

확정표의 값이 코드에 내려앉는 자리 `CommonConfig` 의 절 이름과 행 매핑을 정하는 틀이다. 확정표가 굳어 값을 코드에 옮길 때, 전역 상수를 어디 둘지 고를 때 편다.

[규약 - 코드 컨벤션](규약%20-%20코드%20컨벤션.md) 의 "전역 상수, 기본값은 `CommonConfig` 한 곳"의 양식이다.
확정표 13행이 굳으면 그 값은 코드 어딘가에 박혀야 한다. 어디에 박히는지가 게임마다 다르면 다음 게임이 그 값을 못 찾는다.
그래서 절 이름과 행 매핑을 고정한다. 게임 고유 절은 그 아래에 자유롭게 늘린다.

## 문서

- [CommonConfig 모양](CommonConfig%20모양.md)
- [CommonConfig 필수 절](CommonConfig%20필수%20절.md)
- [CommonConfig 게임 고유 절](CommonConfig%20게임%20고유%20절.md)
- [CommonConfig 검사](CommonConfig%20검사.md)
- [CommonConfig 함정](CommonConfig%20함정.md)
