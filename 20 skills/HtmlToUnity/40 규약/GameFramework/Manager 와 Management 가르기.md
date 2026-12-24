---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# Manager 와 Management 가르기

상위: [GameFramework](GameFramework.md)

## 요약

- 두 갈래다. Manager 는 게임 로직, Management 는 UI 조종이다.
- 기본 분리다. 이유: 로직이 순수 C# 라 재생 없이 돈다 ([하네스에서 도는 코드 쓰기](하네스에서%20도는%20코드%20쓰기.md)).
- 호출 방향 그림을 어기면 되돌린다.

## 규칙

- 하위 UI 는 `GameManager` / `XxxManager` / `XxxManagement` 를 직접 부르지 않는 것이 기본이다.
- 하위 UI 의 데이터 조회는 정적 Helper(`ModeHelper` `CurrencyHelper` `UIFormat`)를 경유한다.
- 하위 UI 에서 위로 올릴 일은 `event` 로 올린다. 쓰기·상태 변경은 Management 가 받아 Manager 를 부른다.
- 어긋난 호출은 되돌리는 것이 기본이다. 다른 구조가 낫다고 보면 근거를 작업 분해 때 보여 교차 확인한다.

## 설계

| | Manager | Management |
|---|---|---|
| 하는 일 | 데이터 처리, 게임 로직 | UI 열고 닫기, 표기 갱신 |
| 형태 | 순수 C# (`BaseManager`) | `MonoBehaviour` (`BaseManagement`) |
| 소유 | `GameManager` | `GameInitialize` 가 만든 GameObject |
| 예 | `SaveManager` `StatManager` `CombatManager` | `LobbyManagement` `ShopManagement` |

```
Manager (게임 로직)  ←──→  Management (Window 조종)     ← 서로 호출 가능
      ↑ 직접 호출 금지            ↑ 직접 호출 금지
Window / Panel / Component  ──→  Helper (정적, 읽기 전용) 만 호출 가능
```

기본 그림이다. 이유: 쓰기·상태 변경이 Management 한 경로로 모여 추적되고, 하위 UI 는 표기만 한다.

```
ModeSelectPopup.OnModeSelected
   → LobbyManagement.HandleModeSelected
      → GameManager.Instance.Mode.SelectMode(...)
```
