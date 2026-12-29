---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-04
---

# CD 팝업 판 안쪽 인셋

상위: [[CD 팝업 카드 규격]]

`Frame` 때문에 좌우 30 을 비운다. `Panel` 직속 밴드는 좌우를 같은 값으로 들이고, 그 값은 30 이상이다. `Frame` 이 판 가장자리에 선을 그리므로 글자가 거기 닿으면 안 된다.

| | 값 |
|---|---|
| 하한 | 30 |
| 자주 쓰는 값 | 35, 40 |
| 한 팝업 안 | 밴드끼리 값을 맞춘다. 세로로 쌓인 밴드의 좌우 모서리가 어긋나 보인다 |

- 30 미만이던 값은 전부 원본을 환산한 잔재였다(`21.5`, `20.5`, `18`, `12.5`, `10`, `0`). 그런 값을 보면 인셋도 같이 의심한다.
- `Frame` 이 어느 판에 붙어 있는지부터 본다. `Panel` 에 `Frame` 이 없고 하위 판(`Bottom` 등)이 제 `BG`+`Frame` 을 든 카드면 30 은 그 안쪽에서 지켜지고 `Panel` 직속은 0 이 맞다. `Panel` 만 보고 위반으로 세지 않는다.
- 판 직속만 재지 말고 한 단계 더 내려가 자식이 밴드를 넘는가를 같이 잰다. 밴드 인셋을 고쳐도 밴드 안 자식이 밖으로 나가면 그대로 삐져나온다.

재는 법. `rect` 로 잰다. 월드 좌표를 쓰지 않는다.

- `PrefabUtility.LoadPrefabContents` 프리뷰 씬에는 Canvas 가 없어 rect 가 0×0 이다([[CD 창의 밴드]] 「프리뷰 씬과 되돌리기」).
- 열린 씬에 `InstantiatePrefab` 하면 rect 는 제대로 나오지만 에디터의 Overlay Canvas 는 `lossyScale` 이 0 이라 `GetWorldCorners` 가 전부 한 점으로 뭉친다. `rect.xMin/xMax` + 부모까지의 `localPosition.x` 합으로 잰다.
- 글자는 `TMP_Text.textBounds` 로 잰다.
- 잰 뒤 `DestroyImmediate` 하고 `EditorSceneManager.ClearSceneDirtiness`(internal, 리플렉션)로 dirty 를 되돌린다. 사용자 씬을 저장하지 않는다.
