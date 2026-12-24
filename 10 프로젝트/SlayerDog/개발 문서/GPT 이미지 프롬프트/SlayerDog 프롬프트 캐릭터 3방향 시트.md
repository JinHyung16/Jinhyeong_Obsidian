---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# SlayerDog 프롬프트 캐릭터 3방향 시트

상위: [[GPT 이미지 프롬프트]]

고른 안으로, 같은 채팅.

```
Take option <N> from your last image, exactly as designed, and draw it as a turnaround sheet: ONE row, 3 equal cells in a 768x256 sheet (each cell 256x256): (1) front view, (2) back view, (3) side view facing right. Idle standing pose, same scale, same ground line and centered in every cell, magenta background. Keep the design, colors and props identical in all three views.
```

이 시트를 받으면 반입한다 ([[GPT 그림 반입기]]): `python _DataExporter/tools/import_gpt_sheet.py idle <키> <시트.png>` → 미리보기 확인 → `--apply`.
