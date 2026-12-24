---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# SlayerDog 프롬프트 공통 그림톤

상위: [[GPT 이미지 프롬프트]]

맨 처음 한 번.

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

## 1-2. 레퍼런스 첨부 문구 (톤앤매너 전용)

앵커를 붙일 때마다 프롬프트 맨 앞에 이 문구를 같이 쓴다.

```
The attached image shows OTHER characters of the same game. It is a STYLE REFERENCE ONLY (tone & manner): dot size, outline treatment, 3-tone shading, palette mood, head-to-body proportion, level of detail.
Do NOT copy any character, pose, outfit, prop or composition from it. Do not make the new character look like a recolor or variation of any attached one. The new character is a different breed and profession, designed only from the text below.
```
