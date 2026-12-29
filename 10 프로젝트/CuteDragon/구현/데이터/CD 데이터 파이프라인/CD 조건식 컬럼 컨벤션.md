---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD 조건식 컬럼 컨벤션

상위: [[CD 데이터 파이프라인]]

`~Condition` 컬럼.

DB 의 조건 문자열은 `Game.Condition.ConditionEvaluator` 가 판정한다.

- 참, 거짓은 `== true` / `== false` 로 명시한다. `TRUE`/`False` 등 대소문자는 가리지 않는다. `!=` 도 된다. `!X` 부정 표기는 아직 동작하지만 새로 쓰지 않는다. 눈으로 놓치기 쉽다.
- 결합은 `&&` `||`, 묶음은 괄호다. 우선순위는 `||` < `&&` < `==`/`!=` < 단항. 그래서 `A() == true && B() == false` 는 `(A()==true) && (B()==false)` 로 읽힌다.
- 조건 함수 하나에 파일 하나다. `Game/System/Condition/Functions/XxxFunction.cs` 에 쓰고 `ConditionRegister.Register()` 안에 `ConditionRegistry.Add(new XxxFunction());` 한 줄을 추가한다. `ConditionRegister` 안에 중첩 클래스로 넣지 않는다.
- 등록은 `GameManager.Bootstrap` 한 곳이 부른다. 어느 계통 매니저 안에서 부르지 않는다([[CD 조건 함수 등록이 걷은 계통 안에 있으면 해금 조건이 전부 거짓이 된다]]).
- DB 가 쓰는 토큰은 클래스명이 아니라 `IConditionFunction.Name` 이다(`EasyStageClearedFunction.Name => "EasyStageCleared"`). 클래스를 개명해도 데이터가 안 깨진다.
