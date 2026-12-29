---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 반경 사다리

상위: [[CD 판 반경과 선 굵기]]

반경은 `Image.PixelsPerUnitMultiplier` 가 정한다. 표시 반경은 보더가 아니라 스프라이트 실측 반경으로 나눈 값이다. `min(width, height)` 이 단을 고른다.

| `min(w,h)` | 배수 | 선(`4 ÷ 배수`) |
|---|---|---|
| 60 이상 | 1.0 | 4px |
| 36 ~ 60 | 1.5 | 약 2.7px |
| 36 미만 | 2.0 | 2px |

- 같은 자리의 판, 덮개, 선택 표시는 틀과 같은 배수를 쓴다.
- 테두리 24 에서 `2 × 24 ÷ 배수` 가 칸보다 크면 모서리가 눌리므로 작은 칸은 배수를 그만큼 올린다.
- 원형 둘은 `Type = Simple` 이라 배수를 안 탄다.
- 컴포넌트 프리팹의 크기는 루트 `sizeDelta` 가 정본이다. stretch 루트뿐인 프리팹은 호스트에서 잰 최솟값을 쓴다. 중앙값을 쓰면 작은 호스트에서 보더가 넘친다. 둘 다 없으면 1080×1920 이다.
- 적힌 `sizeDelta` 가 런타임 크기가 아닌 자리가 있다. 배수는 런타임 최솟값이 정한다. 더 작은 호스트(배지가 작은 호스트 안에 들어간다), 스크롤 셀 크기(그리드 `_cellSize`), 코드가 덮는 크기(`SetOptions` 처럼 행 수로 높이를 넣는 것), 레이아웃이 덮는 크기(`LayoutElement.preferredHeight`) 네 경로다.
- 검증은 「보더 합 > 배치」가 0 인지로 한다. 모든 프리팹을 훑어 `PrefabUtility.GetCorrespondingObjectFromSource` 로 소스별 최솟값을 모은 뒤 `(border.x + border.z) / mult > rect.width` 를 전수로 센다. 에셋의 `rect` 만 보면 위 네 경로가 다 빠진다.
- 보더를 고칠 때는 메타를 손으로 쓰지 말고 `TextureImporter.spriteBorder` → `ImportAsset` 로 넣고 `StartAssetEditing`/`StopAssetEditing` 으로 감싼다. 감싸지 않고 여러 장을 돌리면 아틀라스가 매번 다시 구워진다.
