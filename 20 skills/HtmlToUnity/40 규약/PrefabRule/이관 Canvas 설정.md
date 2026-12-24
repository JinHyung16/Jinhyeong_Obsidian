---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 이관 Canvas 설정

상위: [PrefabRule](PrefabRule.md)

## 요약

- Canvas 네 항목은 프로젝트당 한 번 정한다.
- Reference Resolution 은 PD 착수 질문 3번의 답으로 채운다 ([착수 질문 문안](착수%20질문%20문안.md)).
- 크기·배치는 앵커와 레이아웃으로 잡는다. 픽셀을 환산해 박지 않는다.
- `renderMode` 는 상황마다 다르다. 프리팹에 저장된 값을 믿지 않는다.

## 규칙

- 한 번 정하고 절대 바꾸지 않는다. 이유: 도중에 바꾸면 잡은 배치가 전부 흔들린다.
- 다른 값이 낫다면 착수 확정 때 근거와 함께 고른다.
- 원본 CSS 값은 비율과 의도를 읽는 참고 자료다. 옮겨 적을 수치가 아니다.
- 중첩 Canvas 가 켜질 때마다 루트를 보고 `renderMode`, `worldCamera`, `sortingLayerID` 를 맞추는 것이 기본이다. 이유: 프리팹에 박으면 한쪽이 깨진다.

## 설계

| 항목 | 값 |
|---|---|
| Render Mode | ScreenSpace - Camera |
| UI Scale Mode | Scale With Screen Size |
| Reference Resolution | X 1080, Y 1920 (Portrait 기본). Landscape 기본은 1920×1080 |
| Screen Match Mode | Expand |

위 네 값은 기본값이다.

기본으로 원본 논리 해상도 × Canvas Reference 배율로 좌표를 박는 대신, 환산을 팩토리 `Px()` 한 곳으로 모은다 (UIUX 「환산 상수는 한 곳에서만」).
크기·배치는 앵커, 레이아웃 그룹, `LayoutElement`, `ContentSizeFitter`, `AspectRatioFitter` 로 잡는 것이 기본이다. 이유: 화면 비율이 바뀌어도 앵커가 따라간다.

| 언제 | renderMode | worldCamera |
|---|---|---|
| 에디터에서 프리팹을 열었을 때 | 프리팹에 저장된 값 | 없을 수 있다 |
| 런타임(실기) | `ScreenSpaceCamera` | UI 카메라 |

- 프리팹 인스펙터의 중첩 Canvas 값이 런타임과 달라도 정상이다.
- 판정은 재생 중 `Canvas.renderMode` 를 읽어서 하는 것이 기본이다 (`PLAYMODE=1 Tools/unity-batch.sh`). 이유: 편집 값은 런타임과 달라 측정이 아니다.
