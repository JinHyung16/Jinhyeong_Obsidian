---
분류: 규약
성격: 방향
tags:
  - devunity
  - 규약
---

# UI 를 숨기는 세 방법

상위: [규약 - 최적화](규약%20-%20최적화.md)

창이나 패널을 잠깐 안 보이게 할 때 고르는 표다.

| 방법 | 다시 켤 때 비용 | 꺼져 있는 동안 | 쓰는 때 |
|---|---|---|---|
| `SetActive(false)` | 가장 크다. `OnEnable` 이 모두 돌고 캔버스를 다시 짠다 | `Update` 도 멈춘다 | 드물게 여는 창 |
| `Canvas` 컴포넌트를 끈다 | 작다. 짜 둔 메시를 버리지 않는다 | 스크립트는 계속 돈다 | 자주 여닫는 창 |
| `CanvasGroup` 의 알파 0 | 가장 작았다는 측정이 있다 | 스크립트가 계속 돌고, `blocksRaycasts` 를 같이 꺼야 안 눌린다 | 서서히 사라지는 연출, 작은 묶음 |

- 공개된 측정 하나에서 표시에 든 시간은 `SetActive` 324ms, `Canvas` 61ms, `CanvasGroup` 3.6ms 였다. 요소 수와 버전에 따라 달라지니 비율만 참고하고 대상 기기에서 다시 잰다.
- 알파 0 이면 안 그리는지는 말이 갈린다. 공식 API 문서는 캔버스에 붙은 `CanvasGroup` 의 알파가 0 이면 자식을 렌더하지 않는다고 적었고, 포럼에는 그려진다는 글도 있다. 프레임 디버거로 확인하고 쓴다.
- `Image` 색의 알파만 0 으로 둔 것은 위 셋에 들지 않는다. 화면을 덮는 판이면 겹쳐 그리는 비용이 남을 수 있으니 컴포넌트를 끈다.

## 출처

확인 2026-12-20.

- https://docs.unity3d.com/ScriptReference/CanvasGroup.html
- https://unity.com/how-to/unity-ui-optimization-tips
- 측정값: https://cyberagentgameentertainment.github.io/UnityPerformanceTuningBible/en/tuning_practice_ui.html
- 그려지는지 논의: https://discussions.unity.com/t/are-the-graphics-in-a-canvas-group-with-0-alpha-rendered/560496
