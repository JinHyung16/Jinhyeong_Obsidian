---
층: 함정
tags: [계통/코드, 계통/데이터]
상태: 확정
갱신: 2026-09-29
---

# 조건 함수 등록이 걷은 계통 안에 있으면 해금 조건이 전부 거짓이 된다

## 요약

조건 문자열(`EasyStageCleared(1) == true` 같은 것)은 `ConditionRegister.Register()` 가 함수를 등록해 둬야 판정된다.
이 호출이 `TutorialManager.OnInitialize` 한 곳에만 있어서, 튜토리얼을 걷자 등록이 통째로 빠졌다.
컴파일 0, 콘솔 0 인데 메뉴 해금, 액션 스크립트 조건이 전부 거짓으로 돈다. 등록은 이제 `GameManager.Bootstrap` 첫 줄이 한다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 조건을 채웠는데 메뉴가 안 열린다. `ConditionEvaluator.IsTrue("EasyStageCleared(0) == true")` 도 거짓이다 | 등록 호출이 안 돌았다. 누가 부르는지부터 찾는다 |
| 계통 하나를 걷은 뒤부터 해금, 스크립트 조건이 한꺼번에 죽었다 | 걷은 계통의 초기화가 전역 등록을 대신 하고 있었다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| `GameManager.Bootstrap` | 매니저 등록 전에 `ConditionRegister.Register()` 를 부른다. 두 번 불러도 한 번만 등록한다 |
| `ConditionRegister` | 함수 목록만 든다. 부르는 쪽은 부트스트랩 하나다 |

계통을 걷을 때는 지우는 파일 안에 다른 계통이 기대는 전역 호출(등록, 구독, 시드)이 있는지 `git grep` 으로 먼저 본다.

## 실측

2026-09-29 튜토리얼 파일을 지운 뒤 Play(Main) 부팅. 1-1 을 깬 세이브에서 `EasyStageCleared(1) == true`, `StageCleared(1) == true`, `EasyStageCleared(0) == true` 가 모두 거짓, 스킬 해금 거짓이었다. `git grep ConditionRegister.Register HEAD` 결과는 `TutorialManager.cs:180` 한 줄. 등록을 부트스트랩으로 옮긴 뒤 같은 세이브에서 스킬 참, 히어로, 상점, 펫 거짓(1-2, 1-3, 1-5 조건)으로 기획서 「열리는 순서」와 맞았다. 부팅 콘솔에 표 검증 에러는 없었다.

관련: [[CD 데이터 파이프라인]], [[CD 새 매니저는 세이브 신호를 못 받아 기본값이 조용히 빠진다]]
