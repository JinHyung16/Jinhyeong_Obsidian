---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-05
---

# CD 공통 프리팹 자식 이름과 크기

상위: [[CD 공통 프리팹 재사용]]

| | 규칙 |
|---|---|
| 자식 이름 | 테두리는 `Frame`, 아이콘은 `Icon`, 라벨은 `Label` (`Border`, `Glyph`, `TMP_Common` 로 두지 않는다) |
| 텍스트 버튼 | `Frame` + `Label` 로 형태가 같다 (`Confirm`, `Cancel`, `Select`, `Action`, `Danger`, `Primary`, `Skip`). 크기 240x70 |
| 그리는 순서 | 루트 `Image`(채움) → `Frame` → `Icon` → `Label` → 배지(`RedDot` 등) |
| 라벨 | `TMP_Common` 인스턴스다. 생 `TextMeshProUGUI` 를 놓지 않는다 |

기존 최소 컴포넌트도 먼저 뒤진다: `ItemComponent`, `StatRowComponent`, `GradeFrame`,
`CurrencyComponent`, `TabBar`/`TabButton`, `DifficultyCardComponent`, `StageRowComponent`.
