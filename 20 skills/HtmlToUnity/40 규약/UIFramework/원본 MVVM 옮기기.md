---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 원본 MVVM 옮기기

상위: [UIFramework](UIFramework.md)

## 요약

- 원본의 MVVM 을 그대로 옮기지 않는다.
- 원본 `renderTree()` 는 매번 상태 → 문자열 → DOM 을 다시 뱉는다. 그래서 이관하면 `Model → Builder(VM) → View` 3층이 자연히 생긴다.
- UGUI 에서는 그 층 없이 가는 것이 기본이다. 이유: 프리팹이 View 고, 스크롤·레이아웃 그룹이 배치를 든다.
- 판별법은 「Build」·「VM」·「Render(리스트)」 중 하나가 보이면 원본 프레임워크가 따라 들어온 것이다.

## 규칙

- #강제 [원칙 R2](HtmlToUnity%20원칙.md#R2) 원본 프레임워크의 렌더 구조를 1:1 로 옮기지 않는다.
- 뷰가 받을 것은 키(id)다. 표기값 묶음이 아니다.
- 값은 뷰가 `UI/Helper` 로 당긴다 (GameFramework 「호출 방향」).
- 색·크기·간격·프레임은 프리팹과 `TreeNodeArtSet` 같은 SO 가 든다. 이유: 코드가 상태별로 색을 고르면 프리팹 수정을 코드가 덮는다.
- 좌표 그래프(연결선·밴드)는 스크롤 목록이면 버린다.
- 노드 수백~수천 개 그래프 화면(줌아웃 스킬트리 등)은 `Graph/`(`NodeGraphView`. 메시로 굽는 전용 모듈) 자리다.
- 갈림 기준: 한 축 정렬이 되면 Scroll, 안 되고 수천 개면 Graph.

## 설계

| 원본이 하던 일 | 이관 초기에 생겼던 것 | 지금 |
|---|---|---|
| `render*()` 가 노드 배열을 만든다 | `XxxBuilder.Build()` | 없앤다. 로직은 Helper, 표기는 View |
| 노드마다 CSS 클래스를 확정한다 | `XxxVM` 60필드 구조체 | 없앤다. View 가 Helper 로 당긴다 |
| `left/top` 을 계산해 박는다 | `RowToY()`, `_rowPitch` | 없앤다. 스크롤·레이아웃 그룹 |
| `innerHTML` 을 통째로 갈아끼운다 | `View.Render(nodes, edges, bands)` | `View.Show(keys)` |

사례: 스킬 트리가 `TreeBuilder`(788줄) → `TreeNodeVM`(60필드) → `TreeCanvasView.Render()` 로 굳어, 원본 CSS 판정(`opacity:.55`, `#16261d`)이 C# 상수가 되어 프리팹 수정을 코드가 덮어썼다.
