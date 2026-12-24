---
분류: 지식
성격: 방향
tags:
  - htmltounity
---

# UIUX 세팅 값

상위: [UIUX](UIUX.md)

## 요약

- PD 가 착수 확정(PD 「착수 전 확정」)의 답을 채운다.
- 표 오른쪽 칸의 기본값은 확정값이 무엇이든 출발점으로 쓴다.

## 규칙

- #강제 [원칙 R13](HtmlToUnity%20원칙.md#R13) 이 표가 비어 있으면 착수 전이다.

## 설계

| 항목 | 값 |
|---|---|
| 타깃 플랫폼 / 화면 | |
| Canvas | Render Mode, Scale With Screen Size, Reference 해상도, Screen Match |
| 원본 논리 해상도 → 환산 배율 | 기본은 코드에 직접 곱하는 대신 `Px()` 하나만 통과 |
| 색공간 | Linear 면 반투명 선·딤은 CSS 알파 역산값. 방향은 `Fx.md` 「색공간」. 어두운 딤은 반대 방향 (함정: [어두운 오버레이 알파 역산 방향 착오](어두운%20오버레이%20알파%20역산%20방향%20착오.md)) |
| 폰트 | 기본은 하나, 폴백 0 ([폰트](UIUX%20-%20폰트.md)). 이 기본에서 폰트에 없는 글리프가 뜨면 버그다 |
| 프리팹 위치 | ([PrefabRule](PrefabRule.md)) |
| 프레임워크 | Window → Panel → Component ([UIFramework](UIFramework.md)) |
| 합격 기준 | |
