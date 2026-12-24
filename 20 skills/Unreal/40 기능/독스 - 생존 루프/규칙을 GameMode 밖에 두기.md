---
분류: 기능
성격: 독스
tags:
  - devunreal
  - 기능
---

# 규칙을 GameMode 밖에 두기

상위: [독스 - 생존 루프](독스%20-%20생존%20루프.md)

규칙은 GameMode 안에 없다.

GameMode 는 스테이지를 돌리기만 한다. 몇 분인지, 적이 얼마나 센지는 `FRollBallStageSetup` 으로 받는다.

```
GameInstance          GameMode
StageRules       ->   Setup 을 받아 돌린다
+ 스테이지 번호        규칙은 모른다
```

밸런스를 고칠 때 GameMode 를 열 일이 없다. 열게 되면 그건 규칙이 새어 나온 것이다.
