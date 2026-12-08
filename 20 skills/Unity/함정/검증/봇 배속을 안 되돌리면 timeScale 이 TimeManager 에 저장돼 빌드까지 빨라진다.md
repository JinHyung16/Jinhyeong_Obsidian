---
층: 함정
tags: [계통/검증, 계통/빌드]
---

# 봇 배속을 안 되돌리면 timeScale 이 TimeManager 에 저장돼 빌드까지 빨라진다

## 요약

측정 봇을 빠르게 돌리려고 바꾼 `Time.timeScale` 은 Play 를 꺼도 되돌아가지 않고 `ProjectSettings/TimeManager.asset` 의 `m_TimeScale` 로 저장된다. 게임 코드가 배속을 다시 잡지 않으면 그 값이 커밋될 때 빌드에 그대로 들어간다.
`QualitySettings.vSyncCount` 대입도 `ProjectSettings/QualitySettings.asset` 에 저장된다. 되돌릴 값은 기억한 숫자가 아니라 `git show HEAD:ProjectSettings/QualitySettings.asset` 의 값이다. HEAD 값이 바뀐 줄 모르고 옛 숫자로 되돌리면 파일이 더러워진다.
측정 러너가 끝날 때, Unity 를 다른 작업자에게 넘길 때, Play 를 끌 때마다 `Time.timeScale = 1` 과 프레임 설정을 되돌리고 `git diff ProjectSettings` 를 본다. 밸런스 측정에만 썼더라도 같다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 빌드에서 전투가 약 2배, 파티클과 애니메이션이 3~8배 빠르다. 「속도감이 너무 빠르다」 는 말이 나온다 | `TimeManager.asset` 의 `m_TimeScale` 이 1 이 아닌 채 커밋됐다. 전투에 dt 상한이 있으면 배속보다 덜 빨라진다 |
| 측정 뒤 `git status` 에 `ProjectSettings/QualitySettings.asset` 이 수정됨이다 | `vSyncCount` 를 HEAD 와 다른 값으로 되돌렸다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 측정 끝 | `Time.timeScale = 1`, `Application.targetFrameRate`, `QualitySettings.vSyncCount` 를 HEAD 값으로. 그 뒤 `TimeManager.asset` 의 `m_TimeScale: 1` 과 `git diff ProjectSettings` 확인 |
| 남이 쓰는 Play | 배속을 직접 바꾸지 않고 그 작업자에게 알린다 |

봇 쪽 절차는 [[밸런스 봇 쓰는 법]] 「함정」.

관련: [[검증]]

구현 예: [[CD 봇 배속을 안 되돌리면 timeScale 이 TimeManager 에 저장돼 빌드까지 빨라진다]]
