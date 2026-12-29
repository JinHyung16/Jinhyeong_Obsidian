---
층: 함정
tags: [계통/검증, 계통/빌드]
상태: 확정
갱신: 2026-10-14
---

# 봇 배속을 안 되돌리면 timeScale 이 TimeManager 에 저장돼 빌드까지 빨라진다

## 요약

측정 봇을 빠르게 돌리려고 바꾼 `Time.timeScale` 은 Play 를 꺼도 되돌아가지 않고 `ProjectSettings/TimeManager.asset` 의 `m_TimeScale` 로 저장된다. 게임 코드는 배속을 다시 잡지 않으므로 그 값이 커밋되면 빌드에 그대로 들어간다.
`QualitySettings.vSyncCount` 대입도 `ProjectSettings/QualitySettings.asset` 에 저장된다. 되돌릴 값은 기억한 숫자가 아니라 `git show HEAD:ProjectSettings/QualitySettings.asset` 의 값이다.
측정 러너가 끝날 때, Unity 를 다른 세션에 넘길 때, Play 를 끌 때마다 `Time.timeScale = 1` 과 프레임 설정을 되돌리고 `git diff ProjectSettings` 를 본다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 빌드에서 전투가 약 2배, 파티클과 애니메이션이 3~8배 빠르다. 사용자가 「속도감이 너무 빠르다」 고 한다 | `TimeManager.asset` 의 `m_TimeScale` 이 1 이 아닌 채 커밋됐다. 전투는 dt 상한 0.033 에 걸려 배속보다 덜 빨라진다 |
| 측정 뒤 `git status` 에 `ProjectSettings/QualitySettings.asset` 이 수정됨이다 | `vSyncCount` 를 HEAD 와 다른 값으로 되돌렸다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 측정 끝 | `Time.timeScale = 1`, `Application.targetFrameRate`, `QualitySettings.vSyncCount` 를 HEAD 값으로. 그 뒤 `TimeManager.asset` 의 `m_TimeScale: 1` 과 `git diff ProjectSettings` 확인 |
| 남이 쓰는 Play | 배속을 직접 바꾸지 않고 그 세션에 알린다 |

봇 쪽 절차는 [[CD 쓰는 법|밸런스 봇 쓰는 법]] 「함정」 이 든다.

## 실측

2026-10-08 ~ 10 QA 봇 배속(3, 8)이 남아 저장, 커밋되어 빌드가 빨라졌다. 2026-10-10 사용자: 밸런스 때만 쓰더라도 다 끝나면 원래 시간으로 돌려놔야 한다. 2026-10-14 HEAD 의 `vSyncCount` 가 1 에서 0 으로 바뀐 줄 모르고 1 로 되돌려 파일을 더럽혔다.

관련: [[CD 검증]]
