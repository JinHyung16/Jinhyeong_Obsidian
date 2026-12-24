---
분류: 표현
성격: 방향
tags:
  - htmltounity
  - 표현
뒷받침: 2
---

# DOM CSS UI 표현 더 볼 질문

상위: [표현 - DOM CSS UI](표현%20-%20DOM%20CSS%20UI.md)

## 요약

- 무엇이 CSS 로 그려지고 무엇이 이미지 파일인지 가른다.
- 간격이 적힌 값인지 배분이 만든 결과인지 가른다.
- 폰트는 실제 로드 결과와 cmap 을 잰다.

## 설계

| 주제 | 질문 |
|---|---|
| 그리는 수단 | 무엇이 CSS 로 그려지나(그라디언트, `box-shadow` inset/outer, `border-radius`, `clip-path`, `::before`/`::after`). 무엇이 이미지 파일인가 |
| 전이 | `transition`, `@keyframes`, `:hover`, `:active` 는 각각 무엇을 어떤 시간, 이징으로 바꾸나. 전이가 안 걸리는 변화는 무엇인가 |
| 간격 | 간격이 적힌 값인가, `space-between` · `gap` · 음수 마진 · 크기 0 요소가 만든 배분인가 |
| 내용 폭 | 내용이 폭을 정하는 상자(`width:auto`)가 있나. 어떤 상태에서 폭이 바뀌나 |
| 반응형, 겹침 | `flex-wrap`, `%`, `rem`, `vh`, 미디어 쿼리가 있나. `z-index` 덮개는 무엇을 가리나 |
| 배경 | 배경이 `background-repeat` 타일인가, 늘림인가 |
| 폰트 로드 | 요청한 굵기가 실제로 로드됐나, 합성 볼드인가(가설). 측정은 `document.fonts.ready` 뒤인가 |
| 글자 | 문구의 비ASCII 코드포인트 전수가 우리 폰트 cmap 에 있나 |
| 입력 | 입력이 문서 하나에 위임됐나. `alert()` 같은 브라우저 네이티브 UI 가 있나 |
