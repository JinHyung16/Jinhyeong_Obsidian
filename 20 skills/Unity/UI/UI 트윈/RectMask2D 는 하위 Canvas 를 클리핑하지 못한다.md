---
tags: [계통/UI]
---

# RectMask2D 는 하위 Canvas 를 클리핑하지 못한다

상위: [[UI 트윈]]

화면 밖으로 미끄러지는 패널은 잘라 줄 뷰포트가 필요한데, 안쪽 패널이 `overrideSorting` 캔버스를 가지면 마스크가 안 먹는다.

- 안쪽 `Canvas` 를 떼고 뷰포트 캔버스 하나가 정렬을 갖는다(하이어라키 순서로 앞뒤).
- 또는 마스크를 포기하고 이동 거리를 줄인 뒤 알파로 마무리한다.

`Canvas` 를 떼면 `Canvas.enabled` 로 숨길 수 없다. `SetActive` 로 바꾸면 `OnDisable` 이 돌아, 거기서 풀 반납을 하면 전환마다 내용이 사라진다. `CanvasGroup`(`alpha` + `blocksRaycasts`)으로 숨긴다.

예외: 마스크와 `overrideSorting` 캔버스가 같은 GameObject 면 먹는다.
