---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# TMP 스프라이트 크기

상위: [UIUX - 폰트](UIUX%20-%20폰트.md)

## 요약

- 스프라이트가 활자와 같은 크기로 앉게 만드는 법이다.
- `faceInfo.pointSize` 가 0 이면 TMP 가 `ascentLine / metrics.height` 로 정규화해 `metrics.height` 는 최종 크기에 영향이 없다.
- 기본으로 `metrics` 를 글리프 바운딩박스 그대로 두고, 크기는 `scale` 하나로 잡는다.

## 설계

```
렌더 높이   = ascentLine / pointSize * fontSize * spriteCharacter.scale
렌더 폭     = 렌더 높이 * metrics.width / metrics.height     (종횡비는 metrics 가 정한다)
advance     = 렌더 높이 * metrics.horizontalAdvance / metrics.height
baseline까지 = 렌더 높이 * metrics.horizontalBearingY / metrics.height
```

`metrics` 는 비율만 맞으면 된다.

```
scale = 목표높이(em) / (ascentLine / pointSize)
```

목표 높이는 바꾸기 전에 폴백이 그리던 값을 실측한다.

```csharp
tmp.text = "A" + (char)0x2605 + (char)0x221E + "H"; tmp.ForceMeshUpdate(true, true);   // 별 + 무한대
var ci = tmp.textInfo.characterInfo[i];
// 높이 = topLeft.y - bottomRight.y,  yMax = topLeft.y - baseLine,  advance = xAdvance - origin
// 주의: 월드스페이스 TMP 는 0.1 배수가 끼어 있다 — fontSize 가 아니라 fontSize/10 으로 나눠야 em 이 된다
// 주의: 활자 쪽 실측값에는 SDF 패딩이 포함된다. 스프라이트에도 같은 여유를 주면 상쇄된다
```

사례: `∞` 를 LiberationSans 폴백에서 스프라이트로 내린 오차. 높이 +1.2%, yMax +0.4%, advance +0.25%.
