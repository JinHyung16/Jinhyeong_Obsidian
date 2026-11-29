---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# GPT 이미지 프롬프트 — 캐릭터 → 배경 장식 → 재화 → UI

GPT 앱에 그대로 붙여 넣는 프롬프트 모음. 프롬프트 본문은 영어다 (이미지 모델은 영어가 더 정확하다). 설명은 한국어.

## 0. 쓰는 법

1. **한 채팅 하나로 끝까지 간다.** 채팅을 바꾸면 그림톤이 흔들린다. 새 채팅이 필요하면 §1 과 승인된 그림 한 장을 같이 붙인다.
2. **§1 그림톤 블록을 맨 처음 한 번 붙여 넣는다.**
3. **레퍼런스는 톤앤매너 전용이다.** GPT 는 첨부한 그림을 그대로 베낀다 — 만들 캐릭터 본인을 첨부하면 계속 같은 그림이 나온다. 그래서
   - 첨부는 **그 캐릭터를 뺀 앵커 시트**(`anchor_<키>.png`)만 한다. 다른 9명이 보이니 도트 크기 · 외곽선 · 명암 · 2등신 비율만 배우고, 모양은 베낄 대상이 없다.
   - 모양(견종 · 직업 · 소품 · 색)은 **글로만** 지시한다 (§2 표).
   - 앵커는 `python _DataExporter/tools/import_gpt_sheet.py anchors` 로 만든다 → `_DataExporter/preview/gpt_refs/`
4. **시안을 4안씩 먼저 받는다.** 한 번에 한 안만 시키면 늘 비슷한 안이 나온다. 2×2 로 서로 다르게 받아 고른 뒤 3방향으로 간다 (§2).
5. **순서를 지킨다.** 캐릭터 → 배경 장식 → 재화 → UI. 앞 단계에서 승인된 그림 한 장은 다음 단계 톤 기준으로 첨부해도 된다 (캐릭터가 아닌 것을 만들 때는 베낄 위험이 없다).
6. **한 번에 한 장(또는 한 시트).** 여러 개를 한꺼번에 시키면 뒤로 갈수록 톤이 무너진다.
7. **마음에 안 들면 처음부터 다시 시키지 말고 "같은 그림에서 X 만 바꿔"로 고친다.** 앵커와 닮았다면 "less like the attached ones: change the silhouette, hat shape and prop" 로.
8. 배경은 전부 **단색 마젠타(#FF00FF)** 로 받는다 — 투명 PNG 가 안 나와도 우리 쪽에서 지울 수 있다.
9. 받은 그림은 그대로 게임에 안 들어간다. 시트 그대로 반입기에 넣으면 64 도트 격자 · 팔레트 · 바닥선 · 테두리 · 그림자를 게임 규격으로 맞춘다 (§6). GPT 는 **모양 · 색 · 분위기**만 맞추면 된다.

## 1. 공통 그림톤 (맨 처음 한 번)

```
You are creating assets for a 2D indie survivor game called "SlayerDog".
All images must follow this exact art style from now on. Do not deviate.

STYLE
- Chunky pixel art. Every dot must be a clear, hard-edged square. Equivalent to a 64x64 pixel canvas per character, upscaled with nearest-neighbor. No anti-aliasing, no blur, no smooth gradients, no dithering noise.
- 1-pixel dark outline in a darker shade of the SAME hue as the part it surrounds (never pure black).
- Flat color per part with exactly 3 tones of shading: light from the upper-left, shade on the lower-right. No other lighting.
- Limited, warm, readable palette. Mid saturation. Colors must stay readable when tinted slightly.
- Characters: REAL dog breed faces and silhouettes (ears, muzzle, tail identify the breed), "super-deformed" proportions, about 2 heads tall, big head, small body, short legs. Slightly exaggerated cute-but-tough expression.
- Each character shows 2-3 job props that read the profession at a glance (hat, cape/clothing, weapon).
- Quarter-view game: the camera looks slightly down. Characters stand on a ground line near the bottom of the canvas.

BACKGROUND OF EVERY OUTPUT
- Solid flat magenta #FF00FF, nothing else. No ground shadow, no floor, no gradient, no text, no logo, no watermark, no frame.

DO NOT
- No realistic or painterly rendering, no 3D look, no glossy highlights, no soft shadows, no extra characters, no text.

Reply "ready" and wait for my first request.
```

### 1-2. 레퍼런스 첨부 문구 (톤앤매너 전용)

앵커를 붙일 때마다 프롬프트 맨 앞에 이 문구를 같이 쓴다.

```
The attached image shows OTHER characters of the same game. It is a STYLE REFERENCE ONLY (tone & manner): dot size, outline treatment, 3-tone shading, palette mood, head-to-body proportion, level of detail.
Do NOT copy any character, pose, outfit, prop or composition from it. Do not make the new character look like a recolor or variation of any attached one. The new character is a different breed and profession, designed only from the text below.
```

## 2. 캐릭터 (10)

캐릭터마다 같은 세 걸음이다: **시안 4안 → 3방향 시트 → 걷기 시트**. 첨부는 앵커 한 장뿐이고, 모양은 아래 표의 글이 정한다.

### 2-1. 캐릭터 설명 블록 (글로만 지시하는 부분)

| 키 | 블록 (영어, 그대로 붙인다) |
|---|---|
| shiba | Shiba Inu "Wandering Samurai". Orange-red fur #DE7C36 with cream #FCEED6 on cheeks, brows and muzzle, small upright triangular ears, curled tail, medium muzzle. Conical straw hat (kasa) worn low over the ears. Dark indigo gi #3A3C52 with cream inner collar and a red belt. Green cape #589C38 with a lighter edge, hanging behind. Katana held at the hip in the right hand. Expression: calm, half-lidded, confident. |
| jindo | Jindo dog "Joseon Military Officer". Near-white fur #F6F0E4 with pink inner ears, upright ears, curled tail, medium muzzle. Black horsehair hat (gat) with brim. Royal-blue cheollik robe #344892 with white inner collar and red belt, flared hem. Korean composite bow (gakgung) in hand. Expression: stern, focused. |
| akita | Akita "Ninja". Rust-orange fur #CC6634 with cream cheeks, upright ears hidden under a hood. Dark purple-gray hood and robe #3A324E with a dark belt, red scarf #CE2C38 covering the lower face. Throwing stars (shuriken) in hand. Expression: narrowed eyes, sneaky. |
| chow | Chow Chow "Shaolin Monk". Golden-tan fur #D69248 with a big lion-like mane #E2A054, short muzzle, small round ears, purple-blue tongue #6E4696 slightly out, curled tail. Bare head. Saffron monk robe (kasaya) #F09C2C worn over one shoulder with a red sash #B6342A and wooden prayer beads #6E4028. Long wooden staff. Expression: serene, tiny smile. |
| pug | Pug "Taoist Sage". Fawn fur #E6C492 with a black muzzle and black folded ears #3E3438, short flat muzzle, curled tail. Small Taoist cap (daoguan). Pale-blue wide-sleeve robe #CEDCEE with dark trim and belt, flared hem. Paper talisman held in one hand, small gourd at the belt. Expression: sleepy, wise. |
| shepherd | German Shepherd "Paladin". Tan fur #CC9252 with a black saddle marking #463834 on the back, long muzzle, tall upright ears, straight tail with black tip. Silver plate armor #BCC6D6 with lighter plates, blue tabard #3C5CB8, gold belt, small circlet on the head. Shield in one hand, warhammer in the other. Expression: noble, determined. |
| poodle | Poodle "Archmage". Fluffy white fur with a soft lavender tint, puffy pom-pom head and curly ears, pom-pom tail. Tall purple wizard hat #5442B0. Purple robe #5442B0 with star patterns, gold belt, cyan buckle #5AE0F0, flared hem. Magic staff topped with a glowing cyan orb. Expression: smug, sparkling eyes. |
| husky | Siberian Husky "Viking Berserker". Blue-gray fur #768298 with a white face mask and white tail tip, upright ears under a helmet, bright blue eyes #4696E6, curled tail. Horned viking helmet. Brown leather tunic #7C5638 with a fur collar #A08060, dark belt with gold buckle. Brown fur cloak #96724A. Big battle axe. Expression: wild grin. |
| beagle | Beagle "Forest Ranger". White body with a tan head #BC7434, white blaze, long floppy brown ears #A05C28, white tail tip, straight tail. Green feathered ranger hat. Green tunic #48823E with a brown belt and gold buckle, brown cloak #7C5C36. Tall longbow. Expression: cheerful, alert. |
| dachshund | Dachshund "Pirate Gunner". Reddish-brown fur #A04A28 with cream chest #D68C5A, very long body, short legs, long muzzle, long floppy ears, straight tail. Black tricorne hat with gold trim and an eyepatch. Red captain's coat #B2282C with gold trim, white shirt, dark belt with gold buckle. Short handheld cannon. Expression: cocky smirk. |

### 2-2. 시안 4안 (앵커 첨부)

`anchor_<키>.png` 를 첨부하고 보낸다. `<표의 한 칸>` 에 위 표의 블록을 붙인다.

```
(§1-2 의 레퍼런스 문구를 여기에 붙인다)

Design 4 DIFFERENT options of this character on one 2x2 sheet, front view, idle standing pose, same scale and ground line for all 4, magenta background.
The 4 options must clearly differ from each other in headgear/hat silhouette, outfit cut, prop size and shape, and facial expression, while all of them follow the CHARACTER description (breed, profession, main colors, prop type).

CHARACTER
<표의 한 칸>
```

마음에 드는 한 안이 없으면 "keep option 2's face, take option 4's outfit" 처럼 안을 섞어 달라고 하면 된다.

### 2-3. 3방향 시트 (고른 안으로, 같은 채팅)

```
Take option <N> from your last image, exactly as designed, and draw it as a turnaround sheet: ONE row, 3 equal cells in a 768x256 sheet (each cell 256x256): (1) front view, (2) back view, (3) side view facing right. Idle standing pose, same scale, same ground line and centered in every cell, magenta background. Keep the design, colors and props identical in all three views.
```

이 시트를 받으면 반입한다 (§6): `python _DataExporter/tools/import_gpt_sheet.py idle <키> <시트.png>` → 미리보기 확인 → `--apply`.

### 2-4. 걷기 4프레임 (캐릭터당 1회 = 10회)

**준비:** 2-3 을 반입(`--apply`)한 뒤, 그 캐릭터의 idle 3장을 한 번에 첨부한다 — `dog_<키>_idle.png` (정면) · `dog_<키>_idleup.png` (뒷면) · `dog_<키>_idleside.png` (오른쪽 옆). **걷기는 앞의 톤앤매너 단계와 반대로 "똑같이" 그려야 하므로 본인 그림을 첨부한다.** 첨부 PNG 는 투명 배경인데, GPT 가 검정이나 흰색으로 깔아 버리면 안 되니 프롬프트에 투명 = 마젠타로 다루라고 적어 뒀다.

**한 번에 3방향 × 4프레임 = 12칸 시트 한 장**을 받는다. 칸 하나는 256×256, 시트는 1024×768.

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

`<KEY>` 는 shiba · jindo · akita · chow · pug · shepherd · poodle · husky · beagle · dachshund 로 바꾼다.

**3방향이 한 시트에서 어긋나면** (캐릭터가 달라 보이거나 칸이 안 맞을 때) 방향별로 쪼갠다. 같은 프롬프트에서 첨부를 그 방향 idle 1장으로 줄이고, "3 rows" 를 "1 row" 로, 시트 크기를 1024×256 으로 바꾼다.

**받은 파일 이름** (후처리 때 우리가 붙인다)

| 시트 위치 | 파일 |
|---|---|
| 1행 (정면) 1~4열 | `dog_<키>_walk0` ~ `walk3` |
| 2행 (뒷면) 1~4열 | `dog_<키>_walkup0` ~ `walkup3` |
| 3행 (옆면) 1~4열 | `dog_<키>_walkside0` ~ `walkside3` |

## 3. 배경 장식 (맵 10)

**캐릭터보다 살짝 눌러 둔다** — 채도 약 65%, 밝기 약 90%, 어두운 쪽. 캐릭터가 위에 떠야 한다.

### 3-1. 바닥 타일 (맵당 1세트 = 변형 4장)

타일은 이음새가 안 보여야 한다. 맵마다 이 틀 + 표의 "바닥" 칸.

```
Seamless tileable ground texture, top-down quarter view, same pixel art style as before (chunky square dots, 3-tone shading, no outline needed for ground). Square canvas. It must tile in all directions with no visible seam. Low contrast so characters stand out. Subtle details only (scattered small stones, patches, tiny flowers).
Make 4 variants of the same ground on one sheet (2x2), each tileable, clearly the same material.

GROUND
<아래 표의 바닥 칸>
```

### 3-2. 소품 (맵당 3개)

소품 하나씩, 그림자 없이. 틀:

```
One standalone environment prop for a quarter-view pixel art game, same style as before (chunky square dots, 1px darker same-hue outline, 3-tone shading, light from upper-left). Slightly desaturated so characters stand out. Centered, base of the object near the bottom of the canvas, no ground shadow, magenta background.

PROP
<아래 표의 소품 칸>
```

| # | 맵 | 바닥 | 소품 1 | 소품 2 | 소품 3 |
|---|---|---|---|---|---|
| 1 | 벚꽃 설산 | Snowy ground, white and pale pink petals scattered. | Cherry blossom tree with pink canopy and dark trunk | Snow-capped boulder | Stone garden lantern covered with a bit of snow |
| 2 | 궁궐 활터 | Packed ochre-yellow dirt of an archery ground. | Korean palace wall segment with roof tiles and colorful dancheong trim | Old pine tree, twisted trunk | Archery target on a wooden stand |
| 3 | 달밤 기와지붕 | Dark navy roof tiles, rows of curved tiles. | Blue paper lantern on a short pole | Brick chimney with a tiny puff of smoke | Red paper lantern on a short pole |
| 4 | 대나무 산사 | Mossy green stone and moss patches. | Bamboo cluster, 3-4 tall stalks | Small stone stupa | Temple bell under a small wooden frame |
| 5 | 안개 선계 | Jade-green misty cloud floor, soft swirls. | Floating rock island piece with a little grass | Peach tree with pink peaches | Wooden pillar covered with paper talismans |
| 6 | 성채 광장 | Gray cobblestone plaza. | Tall banner on a pole, blue with gold emblem (no text) | Wooden barrel with iron bands | Stone fountain with water |
| 7 | 마탑 서고 | Deep purple patterned carpet. | Tall bookshelf full of books | Standing gold candelabra with flames | Large glowing amethyst crystal cluster |
| 8 | 빙하 피오르 | Blue ice surface, cracks and frost. | Sharp ice spike cluster | Carved rune stone with glowing blue runes | Snow-covered pine tree |
| 9 | 거목 숲 | Dark green forest floor with fallen leaves. | Big red-capped mushroom cluster | Mossy tree stump with roots | Leafy vine bush |
| 10 | 해골섬 갑판 | Weathered wooden ship deck planks. | Wooden barrel | Black iron cannon on a wooden carriage | Wooden cargo crate |

## 4. 재화 · 픽업

아이콘 하나씩. 색은 제안이고 바꿔도 된다. 작게 보여도 읽히는 단순한 모양.

```
One small game pickup icon, same pixel art style as before (chunky square dots, 1px darker same-hue outline, 3-tone shading, light from upper-left). Simple bold silhouette that stays readable at 32 pixels. Centered on a square canvas, magenta background, no shadow.

ICON
<아래 표의 칸>
```

| 이름 | 쓰임 | 블록 |
|---|---|---|
| 사료 | 판 끝에 모이는 기본 재화 | A single dog-kibble nugget (brown, round with a small bone-shaped notch), slightly shiny top-left. |
| 슈퍼 DNA | 영구 강화 재화 | A small double-helix DNA strand in violet and pink with 2-3 tiny sparkles. |
| 경험치 조각 | 적이 떨어뜨리는 경험치 | A small cyan-blue faceted gem shard, bright top-left facet. |
| 고기 | 체력 30% 회복 | A cartoon meat-on-the-bone (drumstick style), brown-red meat, cream bone. |
| 자석 | 경험치를 전부 끌어옴 | A classic horseshoe magnet, red body with silver tips. |
| 상자 | 보상 상자 | A small wooden treasure chest with gold trim, closed, quarter view. |

글로우(빛무리)는 따로 안 받는다. 우리 쪽에서 합성한다.

## 5. UI

게임 UI 는 **짙은 남색 바탕 + 금색 테두리 + 사선으로 깎은 모서리**가 기본 어휘다. 면은 **흰색 · 회색 계조로 그려 받는다** — 색은 게임에서 곱해서 입힌다 (한 장으로 모든 패널 색을 낸다).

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

## 6. 받은 뒤 — 반입기 `_DataExporter/tools/import_gpt_sheet.py`

GPT 에서 받은 시트를 그대로 넣으면 게임 규격으로 맞춘다. **먼저 미리보기만 쓰고, 눈으로 본 뒤 `--apply`.**

| 하는 일 | 명령 (저장소 루트에서) |
|---|---|
| 톤앤매너 앵커 만들기 | `python _DataExporter/tools/import_gpt_sheet.py anchors` |
| 3방향 idle 시트 반입 (2-3) | `python _DataExporter/tools/import_gpt_sheet.py idle <키> <시트.png>` |
| 걷기 시트 반입 (2-4, 3행 × 4열) | `python _DataExporter/tools/import_gpt_sheet.py walk <키> <시트.png>` |
| 방향 한 줄만 받았을 때 | `python _DataExporter/tools/import_gpt_sheet.py walk <키> <줄.png> --dir side` (`down` · `up` · `side`) |
| Sprites 에 반영 | 위 명령 끝에 `--apply` |
| 도구 자체 검사 | `python _DataExporter/tools/import_gpt_sheet.py selftest` |

미리보기는 `_DataExporter/preview/gpt_import/<키>/` 에 나온다. `report.png` 가 위쪽 줄 = 기준 idle, 아래 = 새 프레임이고, 터미널에는 프레임마다 "기준과 몇 % 다름" 이 찍힌다. **"캐릭터가 달라짐"(35% 초과)이나 "앞 프레임과 같음"(1% 미만)이 뜨면 그 시트는 GPT 에 다시 받는다.**

| 단계 | 반입기가 하는 일 |
|---|---|
| 지우기 | 마젠타(또는 투명) 배경 제거. 배경색이 캐릭터 색(밝은 외곽선 등)과 비슷하면 멈추고 마젠타로 다시 받으라고 한다 |
| 자르기 | 칸 크기가 256 이 아니어도 256 으로 맞춘다 |
| 맞추기 | 기존 idle 의 키 · 가운데 · 바닥선에 맞춘다. 방향 안의 프레임은 같이 움직여 위아래 뜀(한 도트)이 보존된다 |
| 줄이기 | GPT 도트 격자의 어긋남을 찾아 64 도트로 줄이고 ×4 최근접으로 256 을 만든다 |
| 색 | 걷기는 기존 idle 팔레트로, idle 은 새 그림 자신의 색으로 맞추고 번진 배경색을 지운다 |
| 테두리 · 그림자 | idle 은 주인공 밝은 1도트 외곽선과 바닥 그림자를 붙인다 (GPT 에는 요청하지 않았다). 걷기는 기존 그림자를 그대로 쓴다 |
| 이름 | `dog_<키>_idle · idleup · idleside`, `dog_<키>_walk · walkup · walkside` + 0~3 |

- 같은 이름으로 덮어쓰므로 `.meta`(GUID · 피벗 · PPU)가 그대로 남아 프리팹 · 스킨 참조가 끊기지 않는다. 새 이름이 생길 때만 `python _DataExporter/tools/build_meta.py`.
- 한계: GPT 의 도트가 64 격자와 안 맞으면 1도트 선이 일부 끊긴다. 4×4 다수결과 팔레트 맞추기로 정리하지만, 미리보기에서 눈으로 거른다.
- 배경 장식 · 재화 · UI 는 이 반입기 대상이 아니다. 받으면 같은 방식으로 따로 맞춘다.

## 7. 단계별 승인 기준 (다음 단계로 가기 전)

| 단계 | 통과 조건 |
|---|---|
| 캐릭터 | 앵커 속 누구와도 닮지 않았다 · 세 방향이 같은 캐릭터로 읽힌다 · 견종이 실루엣만으로 보인다 · 모자와 무기가 직업을 말한다 · 10명이 같은 그림톤 · 반입 미리보기에 "캐릭터가 달라짐"이 없다 |
| 배경 | 타일 이음새가 안 보인다 · 소품이 캐릭터보다 눈에 안 튄다 · 맵마다 색 분위기가 구분된다 |
| 재화 | 32 픽셀로 줄여도 무엇인지 읽힌다 · 6개가 서로 색이 겹치지 않는다 |
| UI | 흰 면이 그레이 3단으로만 그려졌다 · 모서리 깎임이 모든 조각에 같다 |
