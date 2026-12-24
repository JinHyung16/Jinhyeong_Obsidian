---
분류: 기능
성격: 독스
tags:
  - devunreal
  - 기능
---

# BeginPlay 는 Setup 보다 먼저 돈다

상위: [독스 - 생존 루프](독스%20-%20생존%20루프.md)

`SpawnActor` 가 돌아오기 전에 `BeginPlay` 가 끝난다. 그래서 스포너가 `Setup` 을 부르는 시점에는 이미 `BeginPlay` 가 지나갔다.

`BeginPlay` 에서 종류를 보고 무엇을 정하면 그때 종류는 아직 기본값이다. 운석의 목표 높이가 안 잡혀 끝없이 떨어지는 증상이 이것이었다.

종류에 따라 정할 것은 `Setup` 안에서 정한다.
