---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# SlayerDog 프롬프트 배경 장식

상위: [[GPT 이미지 프롬프트]]

맵 10.

캐릭터보다 살짝 눌러 둔다. 채도 약 65%, 밝기 약 90%, 어두운 쪽. 캐릭터가 위에 떠야 한다.

## 3-1. 바닥 타일 (맵당 1세트 = 변형 4장)

타일은 이음새가 안 보여야 한다. 맵마다 이 틀 + 표의 "바닥" 칸.

```
Seamless tileable ground texture, top-down quarter view, same pixel art style as before (chunky square dots, 3-tone shading, no outline needed for ground). Square canvas. It must tile in all directions with no visible seam. Low contrast so characters stand out. Subtle details only (scattered small stones, patches, tiny flowers).
Make 4 variants of the same ground on one sheet (2x2), each tileable, clearly the same material.

GROUND
<아래 표의 바닥 칸>
```

## 3-2. 소품 (맵당 3개)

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
