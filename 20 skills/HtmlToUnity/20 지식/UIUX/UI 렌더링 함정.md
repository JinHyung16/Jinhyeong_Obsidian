---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# UI 렌더링 함정

상위: [UIUX](UIUX.md)

## 요약

- 실제로 걸렸던 렌더링 함정이다.
- 9-slice 와 중첩 Canvas 가 특히 조용히 틀어진다.
- 비율이 안 맞는 rect 에서 스틸(contain)과 영상(cover)이 갈린다.

## 설계

- 한 GameObject 에 Graphic 하나. TMP 오브젝트에 `AddComponent<Image>()` 는 null → NRE.
- `Image.type = Filled` 는 sprite 가 없으면 무시된다.
- `Image.Type.Tiled` 는 원본 픽셀 크기로 가로·세로 양쪽 반복한다.
- 9-slice 보더는 원본 픽셀 크기로 그려진다. 좌우 합이 배치 크기를 넘으면 가운데가 사라지니 가장 작은 사용처 기준으로 잡는다. 원본 `background-size:100% 100%` 는 9-slice 가 아니라 통짜 스트레치다.
- 세로로 크게 눌리는 장식 아트는 뭉개진다. 캡처 색 단색 판을 깔고 아트는 테두리로만 쓰는 쪽이 낫다.
- 원본 카드·버튼은 거의 전부 `border-radius` 가 있다. 채움과 테두리를 같은 반경으로 맞추고 Source Image 는 채워 둔다.
  사례: 9-slice 프리미티브가 있는데도 색만 채워 `border-radius` 220곳의 Image 390개가 각졌다.
- 9-slice 는 스트레치 존을 보고 판정한다. 기본으로 보더를 장식 두께에 딱 맞추는 대신, 4방향 모두 장식이 끝난 균일(투명) 지점 너머까지 잡는다. 스트레치 존(중앙·엣지 띠 4개)에는 완전 투명 또는 완전 균일 픽셀만 남긴다.
  이유: 경계 안티앨리어스·압축 노이즈 한 줄이 엣지 띠에 걸리면 배치 폭 전체로 늘어 베일이 된다.
  사례: 라인 두께 3px 에 맞춰 잘라 카드 전체가 흰 베일로 덮였고, 투명 지점 7px 까지 늘려 해결했다.
  검증: 보더 기준 5개 존의 알파 `std > 2` 또는 스트레치 축 인접 차 `> 8` 이면 오염이다(스크립트로).
- 중첩 Canvas 는 세트로: `overrideSorting` + `sortingOrder` + `GraphicRaycaster` + 루트와 같은 `renderMode`/`worldCamera`. `worldCamera` 가 비면 WorldSpace 에서 하위가 안 그려진다. 기본은 형제 순서이고, 형제 순서로 안 될 때만 중첩 Canvas 를 쓰는 쪽이 낫다.
- 중첩 Canvas order 는 프리팹에 굽는 대신 런타임에 루트 기준으로 맞추는 것이 기본이다. 이유: 루트 `sortingOrder` 는 창이 열릴 때 들어오므로 `OnEnable` 한 번만 읽으면 뒤 히트 영역에 먹힌다.
- 투명 히트 판은 `raycastTarget` 을 명시적으로 켠다.
- 원본 `clip()`/`overflow:hidden` 이면 마스크를 넣는다.
- 원본 그리기 순서를 계층 순서로 옮긴다. 원본은 SVG 선을 먼저, 노드 `div` 를 나중에 그린다. Unity 는 형제 순서라 풀링으로 뒤집히니 전용 부모를 `SetAsFirstSibling` 으로 고정한다.
- 선이 붙는 점은 셀 중심이 아니라 아이콘 원 중심이다(원본 `y = node.y*YS + 42`). 픽셀 대신 아이콘 rect 기준 비율로 뽑는다.

스틸과 영상이 겹치는 rect

| | 맞추는 방식 | 비율이 다르면 |
|---|---|---|
| `Image.preserveAspect` | contain | 레터박스 |
| `VideoPlayer` 기본 (`aspectRatio`) | cover | 넘치는 쪽이 잘린다 |

사례: rect 0.6555, 소스 0.6806 이라 스틸과 영상 크기가 달랐다.
기본으로 fit 모드가 아니라 컨테이너 rect 를 소스 비율에 맞춘다. 원본 CSS 크기(예: 882×1296)가 소스 비율이다.
