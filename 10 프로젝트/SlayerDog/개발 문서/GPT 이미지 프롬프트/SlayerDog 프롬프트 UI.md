---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# SlayerDog 프롬프트 UI

상위: [[GPT 이미지 프롬프트]]

게임 UI 는 짙은 남색 바탕 + 금색 테두리 + 사선으로 깎은 모서리가 기본 어휘다. 면은 흰색, 회색 계조로 그려 받는다. 색은 게임에서 곱해서 입힌다 (한 장으로 모든 패널 색을 낸다).

공통 틀:

```
UI kit asset sheet for a pixel art game, same chunky square-dot style as before. Panels have a distinctive cut: the top-left and bottom-right corners are chamfered diagonally (cut off), the other two corners are square. Draw ALL surfaces in neutral white/light-gray tones only (top-left lighter, bottom-right darker, a 3-step gradient made of flat dot bands), so the color can be tinted later. Crisp 1-dot border. No text, no icons inside panels. Magenta background. Pieces evenly spaced with clear gaps.

PIECES
<아래 표의 칸>
```

| 세트 | 블록 |
|---|---|
| 패널 | 4 panels: small filled panel (wide), small outlined frame (same size, empty inside), big filled panel (tall), big outlined frame (same size). All with the chamfered corners. Thick enough borders to be 9-slice scaled. |
| 버튼 | 1 wide button in 3 states side by side: normal, pressed (inner shade inverted), disabled (flat, no highlight). Same chamfered corners. |
| 바 | 3 horizontal bars: empty slider/progress track with inner groove; a long fill piece (flat bright with a lighter top row); a small end cap. For HP and XP bars. |
| 원형 | A circular filled badge and a circular ring frame of the same size, for icon slots and portraits. Plus a small circular round button. |
| HUD 아이콘 | 6 tiny HUD icons in a row, bold silhouettes, white/gray tones only: heart, skull (kills), clock, star (level), paw print, gear (settings). |
