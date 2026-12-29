---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD stretch 앵커의 sizeDelta 는 인셋

상위: [[CD 화면 치수와 앵커]]

stretch 앵커에서 `sizeDelta`, `anchoredPosition` 은 좌우 인셋이다.

`anchorMin.x != anchorMax.x` 인 순간 두 값의 뜻이 바뀐다.

| | 점 앵커 (`aMin.x == aMax.x`) | stretch 앵커 (`aMin.x=0, aMax.x=1`) |
|---|---|---|
| `sizeDelta.x` | 실제 폭 | 부모 폭에 더할 값 (보통 음수 = 좌우 인셋 합) |
| `anchoredPosition.x` | 앵커에서의 오프셋 | 좌우 인셋의 차이 / 2 |

```
왼쪽 인셋 = anchoredPosition.x - sizeDelta.x / 2
오른쪽 인셋 = -anchoredPosition.x - sizeDelta.x / 2

sizeDelta.x        = -(왼쪽 인셋 + 오른쪽 인셋)
anchoredPosition.x = (왼쪽 인셋 - 오른쪽 인셋) / 2
```

넣고 싶은 것은 언제나 「좌/우 인셋」이지 폭이 아니다. `offsetMin`/`offsetMax` 를 직접 써도 된다(`offsetMin.x` = 왼쪽 인셋, `offsetMax.x` = -오른쪽 인셋). 한쪽만 N 비우려면 `sizeDelta.x = -2N`, `anchoredPosition.x = +N` 짝으로 준다.
