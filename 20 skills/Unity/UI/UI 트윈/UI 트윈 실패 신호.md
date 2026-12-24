---
tags: [계통/UI]
---

# UI 트윈 실패 신호

상위: [[UI 트윈]]

| 증상 | 원인 |
|---|---|
| 패널을 숨겼는데 트윈이 돈다 | `Canvas.enabled = false` 는 `OnDisable` 을 안 부른다 |
| 완료 처리 Kill 이 무시된다 | 루프에는 끝점이 없다 |
| 패널이 마스크에 안 잘린다 | 안쪽 `overrideSorting` 캔버스 |
| 전환마다 패널 내용이 사라진다 | `SetActive` 의 `OnDisable` 이 풀 반납을 한다 |
| 캡처가 첫 프레임부터 끝 상태다 | 포커스 잃은 뒤의 큰 `unscaledDeltaTime` |

수명 짝은 [[UI 프레임워크]].
