---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 플로우 앱이 뜰 때

상위: [[CD 전투 플로우]]

`GameInitialize.InitAsync` 가 전부를 순서대로 태운다.

| 순서 | 무엇 | 비고 |
|---|---|---|
| 1 | `WindowManagement.Instance.Init` | UI 프레임워크에 루트, 카메라를 물린다 |
| 2 | 로딩 화면 `Play(LoadingType.Start)` | |
| 3 | `DataManager.InitializeAsync` | `Assets/GameData/*.json` → 컨테이너. 이게 되기 전엔 어떤 표도 못 읽는다. 번역이 올라오면 로딩 글자를 다시 쓴다 |
| 4 | `ActionScriptReader.PreloadAsync` | 어드레서블 라벨 `action_script` 의 액션 스크립트 사본을 올린다 |
| 5 | `CombatWorldSpace.Initialize`, `AtlasProvider.LoadAllAsync`, `SpriteLoaders.LoadImmediateAsync` | |
| 6 | `CreateManagers()` → `GameManager.Bootstrap` | 매니저를 한 번에 만든다 |
| 7 | `CreateManagements()` | UI 쪽 Management 들 |
| 8 | `_loadingWindow.CompleteTask()` | 로딩이 끝나면 `LobbyManagement.EnterFirstScreen()` |

`GameManager.Bootstrap()` 의 `Register(new XxxManager())` 순서가 곧 의존 순서다(맨 앞이 `LoginMgr`, `SaveMgr`, 맨 뒤가 `SoundMgr`). 전부 한 번에 만들어 `Initialize()` 를 돌리므로 매니저를 null 체크하지 않는다. `IGameUpdate` 를 구현한 매니저는 `_updatableList` 에 들어가고 `GameManager.Update` 가 그 목록을 돈다. `CombatManager` 가 그중 하나다. 전투에 `MonoBehaviour` 가 따로 없다.
