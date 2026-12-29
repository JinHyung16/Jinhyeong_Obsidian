---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 창과 프리팹

상위: [[HamStack 개발 방식]]

화면은 전부 프리팹이다. 계층과 모양은 프리팹이 들고 코드는 값만 넣는다. 공용 규칙은 [[프리팹 규약]], [[UI 프레임워크]].

## 창의 종류

| 종류 | 쓰는 창 | 규칙 |
|---|---|---|
| Normal | 첫 화면, 로비, 판 | 하나만 열린다. 새로 열면 앞의 것이 닫힌다 |
| Popup | 스테이지 지도, 행동력, 골드, 프로필, 상점, 계정 | 겹쳐 뜬다. 뒤로 가기로 닫힌다 |
| Modal | 아직 없음 | Popup 위 |
| Toast | 로딩 | 맨 위. 뒤로 가기로 안 닫힌다 |

- 겹치는 차례는 `WindowManagement` 가 종류와 연 차례로 정한다. 창이 스스로 정렬 값을 정하지 않는다.
- 입력과 `Tick` 은 맨 위 창만 받는다. 로비는 위에 창이 얹혀도 움직이도록 프리팹의 `_tickWhenCovered` 를 켰다. 판은 꺼져 있어 창이 뜨면 멈춘다.

## 프리팹 자리

| 자리 | 넣는 것 |
|---|---|
| 씬의 `UI_Root` | 켜자마자 보이는 첫 화면, 로딩, 로비 |
| `Resources/UI/Windows` | 화면 |
| `Resources/UI/Popup` | 팝업 |
| `Resources/UI/Panel` | 화면 안에서 가끔 여는 것. 로비의 갈아입기, 가구 모양, 새 친구 |
| `Resources/UI/Components` | 여러 개 찍어 내는 것. 가구, 빈자리, 햄스터, 길의 점, 이펙트 글자 |

- 화면에 늘 있는 것은 창 프리팹에 미리 올리고, 열어야만 보이는 것은 따로 프리팹을 만들어 처음 열 때 읽는다.
- 개수의 끝이 정해진 것은 프리팹에 그만큼 미리 놓고 켜고 끈다. 판의 그루터기 10칸, 햄스터 5마리가 그렇다.
- 실행 중에 `new GameObject` 나 `AddComponent` 를 하지 않는다. 새로 생기는 것은 풀에서 찍는 프리팹뿐이다.

## 창 하나를 더하는 순서

1. `View` 에 `BaseWindow` 를 잇는 클래스를 만들고 `WindowKey` 에 프리팹 경로를 적는다.
2. `UiPrefabAuthor` 에 처음 모양을 적고 메뉴 `HamStack/Author UI Prefabs` 를 누른다. 이미 있는 프리팹은 건드리지 않는다.
3. 그다음부터는 프리팹을 직접 고친다. 코드로 다시 굽지 않는다.
4. 여는 길을 `IGameHost` 와 `GameInitialize` 에 더하고, 로딩에서 미리 읽을 목록에 넣는다.

## 씬 계층

```
CameraRoot      Main Camera, UICamera(오버레이)
EventSystem
GameInitialize
Obj_Root        Object_Root, Managment_Root(WindowManagement), Manager_Root
UI_Root         TitleWindow, LoadingWindow, LobbyWindow
```

빠진 것은 메뉴 `HamStack/Build Main Scene` 이 채운다. 있는 것은 건드리지 않는다. 이름 규칙은 [[이름 짓기와 씬 구성]].
