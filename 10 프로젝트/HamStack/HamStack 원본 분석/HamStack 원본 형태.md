---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 원본 형태

상위: [[HamStack 원본 분석]]

- 코드 제공형. 캔버스 하나, 논리 해상도 `W=360, H=810` (L9). 화면 맞춤은 `min(innerW/W, innerH/H)` 레터박스 (L1737).
- 그림은 대부분 코드(Path2D)로 그린다. 파일은 UI 12장(`bg.webp` `crack` `flower` `hill` `hole` `icon_shuffle` `icon_undo` `leaf` `nut` `seed` `shroom` `stump`)과 폰트 `hand.woff2`뿐. 햄스터 몸·표정·가구·테마 방은 전부 코드 그림 (L1068~1255 KIT, L1416~1490 햄스터).
- `리소스/낙엽/` 13장(acorn amanita aspen chestnut clover daisy ginkgo maple mushroom oak pebble pinecone plum)은 `index.html` 에서 참조하지 않는다. 쓰임 미확인.
- 소리는 파일 0개, WebAudio 합성 (L1045~1064).
