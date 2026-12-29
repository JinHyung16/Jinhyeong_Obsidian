---
층: 함정
tags: [계통/프리팹, 계통/데이터, 계통/UI]
상태: 확정
갱신: 2026-10-01
---

# 색 목록 컴포넌트는 색 이름을 번호로 저장해 enum 순서가 바뀌면 다른 색을 칠한다

## 요약

`UIColorList` 는 상태(보통, 선택, 비활성)마다 칠할 `ColorType` 을 프리팹에 저장한다. 유니티는 enum 을 이름이 아니라 번호로 저장한다.
`ColorType` 은 엑셀 enum 시트에서 구워지므로 행을 끼우거나 지우면 번호가 밀리고, 저장된 번호가 다른 색 이름을 가리킨다. 컴파일도 되고 콘솔도 조용하다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 탭 틀이 녹색, 흰색 같은 엉뚱한 색으로 갈린다 | 저장된 번호가 밀린 enum 에서 `FleetCoreGreen`, `White` 를 가리켰다 |
| 드롭다운 글자가 보라색이다 | 저장된 번호 20 이 `ErodeVioletDeep` 를 가리켰다 |

## 설계

`ColorType` 행을 끼우거나 지운 회차에는 `UIColorList` 를 쓰는 프리팹(`TabButton_Label`, `DropdownOptionComponent`, 영웅 창 탭 셋)의 번호를 지금 enum 으로 다시 맞춘다. 행은 끝에만 붙이면 앞 번호가 안 밀린다.

## 실측

2026-10-01. 옛 번호는 `ColorData` 의 `Id - 1` 이었다(탭 53, 54, 55 = `HologramNormal`, `HologramSelected`, `HologramDisabled`, 드롭다운 1, 20, 3, 8 = `WindowBase`, `Muted`, `PanelRaised`, `Cyan`). enum 이 시트 순서대로 바뀐 뒤 탭은 `FleetCoreGreen`, `White`, `BoltFlash`, 드롭다운 글자는 `ErodeVioletDeep` 을 칠하고 있었다. 지금 번호로 탭 4, 41, 43(`FrameLine`, `HologramNormal`, `HologramDisabled`), 드롭다운 2, 17, 3, 41(`PanelFill`, `Text`, `PanelRaised`, `HologramNormal`)로 맞췄다.

관련: [[옛 UI 톤과 폰트]], [[CD 구조색과 글자]]
