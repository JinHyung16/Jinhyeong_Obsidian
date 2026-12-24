---
분류: 표현
성격: 방향
tags:
  - htmltounity
  - 표현
뒷받침: 2
---

# DOM CSS UI 표현 알아보는 신호

상위: [표현 - DOM CSS UI](표현%20-%20DOM%20CSS%20UI.md)

## 요약

- 보이는 것에 이미지 파일이 없고 CSS 속성이 그림을 만든다.
- 배치를 흐름이 정하고 고정 논리 해상도가 없다.
- 게임판이 canvas 여도 HUD 가 DOM 이면 그 부분은 이 노트를 따른다.

## 설계

| 신호 | 무엇이 보이나 |
|---|---|
| CSS 그림 | 보이는 판, 버튼, 배지에 이미지 파일이 없고 CSS 에 `background`, `border-radius`, `box-shadow` 가 있다 |
| 흐름 배치 | 배치를 `flex`, `margin`, `padding` 흐름이 정하고 고정 논리 해상도가 없다 |
| 섞인 원본 | 게임판이 canvas 여도 HUD, 버튼, 덮개가 DOM 이면 그 부분은 이 노트를 따른다 |
| 폰트 | 문구를 웹폰트나 `system-ui` 폰트 스택이 그리고 기호, 이모지가 섞인다 |
