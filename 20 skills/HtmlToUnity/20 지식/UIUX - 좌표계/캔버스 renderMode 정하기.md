---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# 캔버스 renderMode 정하기

상위: [UIUX - 좌표계](UIUX%20-%20좌표계.md)

## 요약

- `renderMode` 는 상황마다 다르다.
- 인스펙터 값이 아니라 런타임에서 확인한다.

## 설계

| 언제 | renderMode | worldCamera |
|---|---|---|
| 프리팹을 굽는 시점 | `ScreenSpaceOverlay` | 없음 |
| 런타임(실기) | `ScreenSpaceCamera` | `UICamera` |
| 프리뷰 하네스 | `WorldSpace` | 프리뷰 카메라 |

주의: `EventSystem.RaycastAll` 은 `RectTransformUtility.WorldToScreenPoint(rootCanvas.worldCamera, …)` 를 거친다. 안 거치면 전부 `NONE` 이라 「다 막혔다」고 오판한다.
