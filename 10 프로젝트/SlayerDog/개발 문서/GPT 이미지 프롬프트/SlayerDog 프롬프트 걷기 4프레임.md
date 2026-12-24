---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# SlayerDog 프롬프트 걷기 4프레임

상위: [[GPT 이미지 프롬프트]]

캐릭터당 1회 = 10회.

준비: 2-3 을 반입(`--apply`)한 뒤, 그 캐릭터의 idle 3장을 한 번에 첨부한다. `dog_<키>_idle.png` (정면), `dog_<키>_idleup.png` (뒷면), `dog_<키>_idleside.png` (오른쪽 옆). 걷기는 앞의 톤앤매너 단계와 반대로 "똑같이" 그려야 하므로 본인 그림을 첨부한다. 첨부 PNG 는 투명 배경인데, GPT 가 검정이나 흰색으로 깔아 버리면 안 되니 프롬프트에 투명 = 마젠타로 다루라고 적어 뒀다.

한 번에 3방향 × 4프레임 = 12칸 시트 한 장을 받는다. 칸 하나는 256×256, 시트는 1024×768.

```
I attached 3 idle sprites of the same character: front (dog_<KEY>_idle), back (dog_<KEY>_idleup) and side facing right (dog_<KEY>_idleside). Treat their transparent areas as solid magenta #FF00FF.

Draw a walk cycle for this exact character: 3 rows x 4 columns on ONE sheet of 1024x768 pixels. Every cell is exactly 256x256. Row 1 = front view, row 2 = back view, row 3 = side view facing right. Columns = frames 1 to 4 in order.

KEEP IDENTICAL to the attached sprites in every frame
- Same character, face, hat, clothes, props, colors, palette, outline (including the light outer outline), shading and dot size. Do not redraw or restyle anything. Do not add, remove or resize any item.
- Same canvas position: the feet stay on the same ground line in all 4 columns, the character stays horizontally centered, the head size and hat stay identical.
- Pure pixel art: square hard dots, no anti-aliasing, no blur, no new colors, no motion lines, no dust, no shadow under the character beyond what the attached sprite already has.

WHAT CHANGES (only these)
- Frame 1 (contact A): left foot forward, right foot back.
- Frame 2 (passing): feet together under the body, whole body 1 dot (about 4 pixels) higher.
- Frame 3 (contact B): right foot forward, left foot back.
- Frame 4 (passing): same as frame 2.
- Front and back views: the feet step up and down, the hem/cape/robe moves 1 dot with the step. Side view: the legs swing forward and backward in a clear stride.
- Tail, cape/cloak, hat tassels and long ears may sway by 1 dot at most. The weapon and the head do not move.
- Frames 1 and 3 must be mirror-opposites of each other so the loop is smooth. Frame 4 must lead back into frame 1.

Output only the sheet. No labels, no text, no grid lines, magenta background.
```

`<KEY>` 는 shiba, jindo, akita, chow, pug, shepherd, poodle, husky, beagle, dachshund 로 바꾼다.

3방향이 한 시트에서 어긋나면 (캐릭터가 달라 보이거나 칸이 안 맞을 때) 방향별로 쪼갠다. 같은 프롬프트에서 첨부를 그 방향 idle 1장으로 줄이고, "3 rows" 를 "1 row" 로, 시트 크기를 1024×256 으로 바꾼다.

받은 파일 이름 (후처리 때 우리가 붙인다)

| 시트 위치 | 파일 |
|---|---|
| 1행 (정면) 1~4열 | `dog_<키>_walk0` ~ `walk3` |
| 2행 (뒷면) 1~4열 | `dog_<키>_walkup0` ~ `walkup3` |
| 3행 (옆면) 1~4열 | `dog_<키>_walkside0` ~ `walkside3` |
