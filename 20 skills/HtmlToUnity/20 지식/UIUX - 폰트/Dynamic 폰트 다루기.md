---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# Dynamic 폰트 다루기

상위: [UIUX - 폰트](UIUX%20-%20폰트.md)

## 요약

- Dynamic 폰트는 에디터에서 계속 자란다.
- 글리프가 수천 자(한글)면 Dynamic 이 맞다.

## 설계

- 에디터에서 화면을 열 때마다 에셋이 커져 2MB 넘는 diff 가 생긴다.
- 커밋 전에 아틀라스를 비우는 메뉴(`ClearFontAssetData`)를 두는 쪽이 낫다. 런타임 영향은 없다.
