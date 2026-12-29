---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-11-04
---

# CD 팝업 이름은 밴드와 역할

상위: [[CD 팝업 카드 규격]]

이름은 위치 밴드와 역할 두 어휘뿐이다.

`Header`, `Body` 를 쓰지 않는다. 원본 마크업에서 레이아웃만 가져오고 클래스 이름은 가져오지 않는다.

| 무엇 | 이름 | 예 |
|---|---|---|
| 카드, 판 | `Panel` | `Panel` |
| 위치 밴드 | `Top`, `Middle`, `Bottom` | `Panel/Top`, `Panel/Middle` |
| 카드 제목 + 설명 | `Title` / `Desc` | `Top/Title`, `Top/Subtitle` |
| 항목 이름 + 설명 | `Name` / `Desc` | `<역할>Comp/Name`, `<역할>Comp/Desc` |
| 채움, 틀 | `BG`, `Frame` | |
| 컴포넌트 인스턴스 | `<역할>Comp` | |

C# 필드는 그 GameObject 이름 + 타입 접미다, `Name` → `_nameTMP`, `Desc` → `_descTMP`. 새 철자를 발명하지 않고 이웃을 베낀다.
