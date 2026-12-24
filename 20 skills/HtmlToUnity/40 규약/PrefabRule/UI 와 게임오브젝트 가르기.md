---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# UI 와 게임오브젝트 가르기

상위: [PrefabRule](PrefabRule.md)

## 요약

- 프리팹은 UI 와 게임오브젝트 두 갈래다.
- 먼저 가르는 것이 기본이다. 이유: 폴더·규칙·어휘가 다르다.
- 갈래마다 Layer, 좌표, 폴더, 어휘, 코드 위치가 갈린다.

## 규칙

- `Window` / `Popup` / `Panel` / `View` 는 UI 프레임워크 어휘로 남긴다. 월드는 `~Visual` 이 기본이다. 이유: 이름만 보고 갈린다.
- 프리팹 에셋은 접미 없이 오브젝트 이름 그대로 둔다 (`Enemy.prefab`).

## 설계

| | UI 프리팹 | 게임오브젝트 프리팹 |
|---|---|---|
| 무엇 | 창·패널·버튼·리스트 칸 | 적·탄환·미사일·유닛·이펙트 |
| Layer | `UI` | 기본(또는 전용 레이어) |
| 좌표 | `RectTransform` / 앵커 | `Transform` / 월드 좌표 |
| 폴더 | `Assets/<게임명>/Resources/UI/` | `Assets/<게임명>/` 아래 (로드는 `CLAUDE.md` 「로드 규칙」) |
| 어휘 | `Window` `Popup` `Panel` `Component` | `~Visual` (`EnemyVisual` `BulletVisual`) |
| 코드 위치 | `Assets/<게임명>/Scripts/UI/`, 공용 `Assets/Scripts/UI/` (`JinHyung.UI`) | `Assets/<게임명>/Scripts/View/` (`JinHyung.<게임>`) |
