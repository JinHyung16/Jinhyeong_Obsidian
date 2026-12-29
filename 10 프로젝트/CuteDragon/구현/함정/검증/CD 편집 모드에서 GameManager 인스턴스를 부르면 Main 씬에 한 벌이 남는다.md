---
층: 함정
tags: [계통/검증, 계통/부팅]
상태: 확정
갱신: 2026-10-26
---

# 편집 모드에서 GameManager 인스턴스를 부르면 Main 씬에 한 벌이 남는다

## 요약

`GameManager` 는 Play 를 누르면 Main 씬의 `GameInitialize.Awake` 가 만든다. 측정 코드가 만들 일이 없다.
`MonoSingleton.Instance` 는 인스턴스가 없으면 `new GameObject` 로 만든다. 그래서 Play 밖이나 부팅 전에 `GameManager.Instance`(그것을 부르는 `DevCheats.Run` 등)를 부르면 편집 씬에 `GameManager` 가 남는다. 씬이 dirty 로 안 떠 눈에 안 띄고, 그대로 Play 를 누르면 두 벌이 되어 에러가 난다. 같은 `MonoSingleton` 인 `GlobalPrefabPool` 도 같다.
`execute_code` 의 모든 호출 첫 줄을 가드로 시작한다. Play 중이라 믿고 보내는 상태 조회, 로그 읽기도 예외가 아니다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| Play 를 누르자마자 매니저 중복 에러가 난다 | 편집 씬 최상위에 앞서 생긴 `GameManager` 가 있다 |
| 측정 코드는 성공인데 편집 씬 계층에 `GameManager` 가 하나 보인다 | 첫 줄 `var gm = GameManager.Instance` 가 Play 가 꺼진 사이에 돌았다 |
| Play 진입 직후 부른 치트가 엉뚱한 매니저에 들어간다 | `GameInitialize` 보다 먼저 불러 한 벌이 더 생겼다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 모든 Play 확인 코드 첫 줄 | `Application.isPlaying && GameManager.IsValidInstance && GameManager.Instance.IsBootstrapped` 가 아니면 `not ready` 로 빠진다. `IsValidInstance` 는 만들지 않으니 이것부터 본다 |
| 세이브 경로 | `SaveManager.SaveFilePath`(정적)만 읽는다. 매니저를 거치지 않는다 |
| Stop 뒤, MCP 시간 초과 뒤 | 편집 씬 최상위에 `GameManager` 가 없는지 본다. 있으면 지운다 |

`GetProperty("Instance")` 로 리플렉션해 잡을 때는 [[CD 검증이 막힐 때 뚫기]] 「상태를 바꿔야 검증되면 바꾸고 되돌린다」 대로 `BaseType` 을 탄다.

## 실측

2026-10-06, 2026-10-07 사용자가 두 번 지적했다. 2026-10-07 에는 에셋 저장 뒤 Play 가 저절로 꺼진 사이 조회 코드 첫 줄이 편집 씬에 한 벌을 만들었다. 2026-10-26 MCP 시간 초과로 밀린 조회 호출이 Play 종료 뒤 돌아 같은 일이 났다([[CD MCP 시간 초과 뒤 같은 명령이 여러 번 돌아 값이 거듭 곱해지고 Play 가 다시 켜진다]]).

관련: [[CD 검증]]
