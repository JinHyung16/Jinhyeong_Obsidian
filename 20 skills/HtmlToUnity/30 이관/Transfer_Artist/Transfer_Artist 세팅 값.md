---
분류: 이관
성격: 방향
tags:
  - htmltounity
---

# Transfer_Artist 세팅 값

상위: [Transfer_Artist](Transfer_Artist.md)

## 요약

- PD 착수 확정([PD - 착수 질문](PD%20-%20착수%20질문.md))의 답을 PD 가 아래 표에 채운다.
- 값 칸에 적힌 설명(환산 한 곳, 역산값, 4의 배수 등)은 값이 무엇이든 기본으로 적용한다.

## 규칙

#강제 [원칙 R13](HtmlToUnity%20원칙.md#R13) 이 표가 비어 있으면 착수하지 않는다.

## 설계

| 항목 | 값 |
|---|---|
| 타깃 플랫폼 | |
| 화면 방향 | |
| Canvas | Render Mode, Scale With Screen Size, Reference 해상도, Screen Match |
| 원본 논리 해상도 → 환산 배율 | 환산은 한 곳만 통과시킨다 (프로젝트에 스케일 규약이 있으면 그쪽) |
| 프리팹 생성 방식 | 프리팹이 주인(빌더는 초안만) / 빌더가 주인. 확정표 10-b |
| 2D / 3D | |
| 렌더 파이프라인 | |
| 색공간 | Linear 면 캔버스는 감마 합성이라 CSS 알파를 그대로 넣으면 브라우저보다 밝다. 역산값을 쓴다 (`Fx.md` 「색공간」) |
| 리소스 해상도 | Pivot Center, PPU, 모바일은 4의 배수 |
| 아트 루트 | `Assets/<게임명>/Art/`, UI 프리팹 `Assets/<게임명>/Resources/` (CLAUDE.md 「폴더 규칙」) |
| 폰트 | 하나, 폴백 0 |
| 합격 기준 | |
