---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# CuteDragon 에서 가져올 것

상위: [GameFramework](../GameFramework.md)

## 요약

- 새 게임의 프레임워크와 데이터 구조는 새로 짜지 않고 `Unity_CuteDragon` 에서 복사해 시작한다.
- 「없으면 최소 세트를 새로」는 CuteDragon 을 쓸 수 없는 사정이 있을 때만이다. 사정은 확정표에 근거와 함께 적는다.
- 이유: HamStack 이 「프레임워크 없음」으로 적고 최소 세트를 직접 짜다가 창 관리자, Manager/Management, 데이터 컨테이너, 프리팹 중심 구조를 모두 빠뜨렸다 (2026-12-20, 사용자 지적). 규칙은 이미 보관함에 있는데 새로 짜면 매번 이렇게 된다.

## 가져올 것 (경로는 `Unity_CuteDragon/Assets/` 기준)

| 갈래 | 경로 | 비고 |
|---|---|---|
| UI 프레임워크 | `Scripts/UIFramework/` (`Window/`, `Prefab/`, `Motion/`, `BaseComponent.cs`) | 창 밴드, `WindowKey`, `WindowManagement`, 프리팹 풀. `Scroll/` 은 목록 화면이 있을 때 |
| 데이터 구조 | `Scripts/DataLoader/Base/` (`IData`, `IDataKey`, `IDataContainer`, `DataContainer`, `DictionaryContainer`, `SingleContainer` 등), `DataLoader/DataManager.cs` | 게임마다 `Generated/`, `Containers/`, `Editor/` 만 새로 만든다 |
| 게임 데이터 위치 | `GameData/*.json` 한 표에 한 파일 | 값은 코드에 두지 않는다 |
| 코어 | `Scripts/Game/Core/` (`GameInitialize`, `GameRoot`, `GameEvents`, `IGameUpdate`) | `GameRoot` 는 컨테이너 접근자 모음이다. 게임의 컨테이너로 바꾼다 |
| 로직과 UI 조종 | `Scripts/Manager/` (`BaseManager`, `GameManager`), `Scripts/Management/`, 창 쪽 `UIFramework/Window/BaseManagement.cs` | Manager 는 순수 C#, Management 는 UI. 갈래는 [Manager 와 Management 가르기](Manager%20와%20Management%20가르기.md) |
| 저장 | `Scripts/Game/System/Save/` (`SaveData`, `GameSettings`, `DailyReset`) 와 `Manager/SaveManager.cs` | 자기 게임 저장 항목만 바꾼다 |
| 공용 도구 | `Scripts/Utility/` (`Log`, `Extensions`, `Format`, `Random/` 등) | 쓰는 것만 |
| 공용 UI 프리팹 | `Resources/UI/Common/`, `Buttons/` (`TMP_Common`, `SafeArea`, `DimUI`, `RedDot`, `LockComponent` …) | [CD 공통 프리팹 재사용](../../../../10%20프로젝트/CuteDragon/구현/프리팹/CD%20공통%20프리팹%20재사용.md) 의 목록 |

## 가져오는 순서

1. 네임스페이스를 게임 것으로 바꾼다 (`Game.*` → `<회사>.<게임>.*`). 한 번에 일괄로 하고 컴파일 0 에러를 본다.
2. 쓰지 않는 갈래(전투, 도감, 가챠 …)는 지운다. 남기는 기준은 「이 게임이 부르는 것」이다.
3. 의존이 걸린 외부 패키지(Addressables, TextMeshPro, 광고)는 확정표의 로드 방식(10-c)대로 바꾸거나 걷어낸다. 걷어낸 자리는 의도된 차이에 적는다.
4. `Main` 씬을 [이름 짓기와 씬 구성](이름%20짓기와%20씬%20구성.md) 대로 만들고 `GameInitialize` 에 참조를 직렬화한다.
5. 데이터 표를 JSON 으로 옮기고 컨테이너를 만든 뒤 `GameRoot` 접근자를 단다.
6. 그 위에 첫 창을 프리팹으로 저작한다.

## 안 가져올 것

- 전투, 스킬, 도감 같은 CuteDragon 의 게임 규칙 코드.
- `ChickenHero` 의 `Singleton<T>` 기반 `DataManager` (PlayerPrefs 에 골드·이름을 직접 읽고 쓰고, CSV 를 `Start` 에서 읽는다). 로직과 저장이 한 클래스에 섞인 옛 방식이라 새 게임의 기준으로 삼지 않는다. 원본 데이터가 CSV 일 때 `Utility/CSVReader.cs` 만 참고한다.

## 살펴본 범위

- CuteDragon: `Scripts/UIFramework`, `DataLoader`, `Game/Core`, `Manager`, `Management`, `Resources/UI`, `Scenes/Main` 의 계층. 코드는 머리말과 구조만 읽었다.
- ChickenHero: `Assets/Scripts` 폴더 목록과 `DataManager.cs` 머리말만 읽었다. 그 밖은 안 봤다.
- `GameFlow`, `GameScreenType` 은 CuteDragon 소스 검색에 안 나왔다 ([GameFramework 최소 세트](GameFramework%20최소%20세트.md) 표에는 적혀 있다). 첫 화면은 `GameInitialize` 가 Management 를 만들어 연다. 문서와 맞추는 일은 열려 있다.
