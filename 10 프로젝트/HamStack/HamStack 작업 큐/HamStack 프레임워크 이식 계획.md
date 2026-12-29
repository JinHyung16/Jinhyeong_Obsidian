---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 프레임워크 이식 계획

상위: [[HamStack 작업 큐]]

CuteDragon 의 구조로 옮기는 일이다. 규칙은 [[CuteDragon 에서 가져올 것]], [[이름 짓기와 씬 구성]].

| 갈래 | 지금 | 목표 | 상태 |
|---|---|---|---|
| 이름 | `XxxWindow`, `XxxPopup`, `LobbyModel` | 같다 | 끝남 |
| 씬 | CameraRoot, EventSystem, GameInitialize, Obj_Root, UI_Root | 같다 | 끝남 |
| 화면 | 전부 프리팹. 코드로 만든 화면 층은 지웠다 | 같다 | 끝남 |
| 데이터 원본 | Drive 시트 6개를 JSON 으로 받는다 | 같다 | 끝남 |
| 창 프레임워크 | 최소본 다섯(`WindowType`, `WindowKey`, `BaseWindow`, `WindowManagement`, `CButton`) | CuteDragon 원본으로 바꿀지 정한다 | 정하지 않음 |
| 데이터 읽기 | `JsonUtility` 로 직접 | `DataContainer` 와 접근자 | 안 함 |
| 로직과 화면 전환 | `GameInitialize` 한 클래스 | Manager(순수 C#), Management(UI) | 안 함 |

## 남은 순서

1. 데이터를 컨테이너로 옮긴다.
2. `GameInitialize` 를 Manager 와 Management 로 가른다.
3. CuteDragon `UIFramework` 원본으로 바꿀지 최소본과 비교해 정한다.

## 바꾼 이름

| 옛 이름 | 지금 이름 |
|---|---|
| `HomeScreen`(+`.Hud`, `.Sheet`), `HomeHam` | `LobbyWindow`, `LobbyHam` |
| `StageMapScreen` | `StageMapWindow` |
| `PlayScreen` | `PlayWindow` |
| `EnergyWindow`, `GoldWindow` | `EnergyPopup`, `GoldPopup` |
| `MeWindow` | `ProfilePopup` |
| `HomeModel`, `HomeInfo` | `LobbyModel`, `LobbyInfo` |
| `GameRoot` | `GameInitialize` |

- `Home` 이라는 멤버 이름(`GameInitialize.Home`)과 그림 폴더 `Art/Sprites/Home`, 데이터 파일 `HomeInfo.json` 은 그대로 뒀다. 그림 폴더 이름은 아틀라스 설정과 묶여 있다.
- 판 정보, 결과, 되살리기는 따로 창으로 빼지 않고 지도와 판 프리팹 안에 있다.

지금 쓰는 방식은 [[HamStack 창과 프리팹]], [[HamStack 데이터 표와 시트]], [[HamStack 글꼴]] 에 있다.
