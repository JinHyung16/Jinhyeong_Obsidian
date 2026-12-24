---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameFramework 최소 세트

상위: [GameFramework](GameFramework.md)

## 요약

- 먼저 [CuteDragon 에서 가져올 것](CuteDragon%20에서%20가져올%20것.md) 을 본다. 기본은 거기서 복사하는 것이고, 이 문서의 표는 「복사한 뒤 무엇을 남기나」를 가르는 기준이다.
- 이 문서의 표를 처음부터 새로 짜는 길은 CuteDragon 을 쓸 수 없는 사정이 있을 때만이다 (확정표에 근거를 적는다).
- 이 문서 세트는 프레임워크의 사용법이지 코드가 아니다. 코드는 CuteDragon 에 있다.
- 구축 자체가 리스트업 항목이다. 빠뜨리면 패스 ①에서 없는 클래스를 부르는 코드가 나온다.
- 기본으로 그 게임이 실제로 부르는 것만 만든다. 이유: 안 쓰는 코드는 검증되지 않고 다음 게임의 걸림돌이 된다.

## 설계

「필요해질 때」 열은 그 화면이나 요구가 실제로 나왔을 때 더한다.

| 계층 | 최소 세트 (첫 게임) | 필요해질 때 |
|---|---|---|
| Core | `GameInitialize`, `GameManager`, `BaseManager`, `IGameUpdate`, `GameFlow`, `GameScreenType` | (전부 최소) |
| UI | `BaseComponent`, `BaseWindow`, `WindowKey`, `WindowManagement`, `BaseManagement`, `PrefabAuto`/`PrefabLoader`/`PrefabPoolCore` | `Scroll/` (재활용 목록), `Graph/` (대량 노드) |
| Data | `IData`, `IDataKey`, `IDataContainer`, `JsonSettings`, `DataContainer`, `DictionaryContainer`, `DataManager`, `GameRoot` | `DictionaryGroupContainer`, `SingleContainer`, `ListContainer`, 엑셀 exporter, 코드젠 |
| `WindowType` | `Normal`, `Popup` 2개부터 | `HUD`, `GlobalPopup`, `Modal`, `Toast` |
