---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# Awaitable 과 UniTask 고르기

상위: [규약 - 코드 컨벤션](규약%20-%20코드%20컨벤션.md)

Unity 6 에는 엔진이 주는 `Awaitable` 이 있다. 한 프로젝트 안에서는 하나를 기본으로 정한다.

| 상황 | 쓰는 것 |
|---|---|
| 이미 UniTask 를 쓰는 프로젝트 | UniTask ([UniTask 비동기 쓰기](UniTask%20비동기%20쓰기.md)) |
| 패키지를 늘리지 않고 다음 프레임, 몇 초 대기, 메인 스레드 복귀만 쓴다 | `Awaitable` |
| 여러 개를 같이 기다리기, 시간 제한, 새는 작업 찾기가 필요하다 | UniTask |

`Awaitable` 을 쓸 때 지킬 것 두 가지.

- 같은 인스턴스를 두 번 `await` 하지 않는다. 풀에서 돌려 쓰는 객체라 예외나 교착이 난다.
- 컴포넌트가 사라져도 작업은 멈추지 않는다. `destroyCancellationToken` 을 직접 넘긴다.

## 출처

확인 2026-12-20.

- https://docs.unity3d.com/6000.0/Documentation/Manual/async-awaitable-introduction.html
- 지금도 UniTask 가 필요한지 논의: https://discussions.unity.com/t/is-unitask-still-needed/1622120
