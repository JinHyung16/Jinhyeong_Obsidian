---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD UI 창 패널 컴포넌트 세 층

상위: [[CD UI 프레임워크]]

- Window (`BaseWindow` 상속): `WindowKey` 를 클래스에 static 선언, Management 가 `OpenWindow(Key)` 로 연다. 한 번 생성 후 캐싱된다.
  ```csharp
  public static readonly WindowKey<DifficultySelectPopup> Key =
      new WindowKey<DifficultySelectPopup>("UI/Popup/DifficultySelectPopup");
  ```
- 깊이는 `WindowType` 밴드가 정한다. 그 밖에 순서 값을 만들지 않는다. 낮은 밴드부터 `Joystick`, `Normal`, `Passive`, `Popup`, `Modal`, `Toast`, `GlobalPopup` 이다. 밴드 시작 값과 간격의 정본은 `WindowManagement.InitializeDepthInfo` 하나이고 값을 두 번째 자리에 베끼지 않는다.

  같은 밴드 안에서는 나중에 열린 것이 위다(`ReorderDepth` 가 열린 순서대로 depth 를 올린다). 「무조건 맨 위」가 필요하면 밴드를 하나 올린다. 우선순위 상수를 만들지 않는다. 밴드 안에 값이 절대 depth 처럼 보이는 두 번째 축(창마다 우선순위 상수)을 두면 타입이 다른 값이 한 평면에 섞여 비교되지 않는 것끼리 나란히 놓인다.

- `UITest` 씬은 `UITestScene` 컴포넌트가 에디트 모드에서 창을 밴드대로 정렬하고 세이프에어리어를 먹인다(`Assets/Scripts/Game/Test/UITestScene.cs`, 파일 전체가 `#if UNITY_EDITOR` + `[ExecuteAlways]` 다). 창 프리팹을 씬에 끌어다 놓으면 `ObjectChangeEvents` 로 감지해 `Management` 의 `AddWindows()` 등록값대로 depth 를 매기고 `BindCamera` 로 `UICamera` 에 붙인다. Play Mode 없이 겹침을 본다. Game View 를 Simulator 로 두면 에디트 모드에서도 `Screen.safeArea` 가 그 기기 값이다. 기기를 바꾸면 `EditorApplication.update` 폴링이 잡아 `SafeAreaHelper.ApplySafeArea` 를 다시 태운다. 기대값은 임시 `RectTransform` 에 헬퍼를 한 번 태워 뽑고 다른 값일 때만 쓴다. 공식을 베끼지 않는다.

  에디트 모드의 `Screen.width`/`height` 는 그 순간 그려지는 에디터 창 크기다. `safeArea` 만 기기 값으로 덮인다. 둘을 섞어 나눈 앵커가 화면을 튀게 만들고, 그 값과 정상값이 서로를 다시 트리거해 UI 가 왔다갔다한다. 그래서 `UITestScene` 은 Simulator 의 `ScreenSimulation.width/height/safeArea` 와 대조해 어긋나는 틱을 버리고, 적용에 성공한 화면 값만 기억해 다음 틱에 재시도한다. 쓰기는 `Undo` 가 아니라 `EditorUtility.SetDirty` + `MarkSceneDirty` 다. 드래그마다 언두 항목을 쌓지 않는다.

  밴드 수치, 등록 타입, `SafeArea._rectTF` 는 전부 리플렉션으로 런타임 코드에서 읽는다. 에디터 편의를 위해 런타임 코드를 고치지 않는다. 같은 밴드 안 순서는 하이어라키 순서다(아래에 있는 것이 위로 올라온다). 꺼 둔 창은 세지 않고, 창 안에 든 창은 건드리지 않는다. 스위치는 컴포넌트의 `Auto Order`, `Auto Safe Area` 체크, 수동 실행은 컨텍스트 메뉴 `Apply Layout` 이다. 에디터 어셈블리(`*/Editor/`) MonoBehaviour 는 씬 오브젝트에 못 붙는다. `Undo.AddComponent` 가 예외도 로그도 없이 null 을 준다. 씬에 붙일 것은 런타임 폴더 + `#if UNITY_EDITOR` 다.

- 상시 창(`Passive`, `Joystick`)은 `Close()` 로 안 닫힌다. `BaseWindow.Close()` 가 `WindowType.IsPassive()` 에서 되돌아가므로, 여는 화면이 바뀌어도, `CloseAllWindows()` 가 돌아도 살아 있다. 내리는 것은 소유한 Management 의 `ForceCloseWindow(Key)` 뿐이다. 로비 하단 바(`LobbyMenuWindow`)가 로비 계열 화면을 벗어날 때, 조이스틱이 전투를 벗어날 때가 그 자리다. 이 규칙은 프레임워크가 갖는다. Management 쪽에 「이 창은 안 닫는다」 분기를 만들지 않는다.
- 차단 밴드(`Popup`, `Modal`, `GlobalPopup`)만 `IsAnyPopupOpen()`, `OnAllPopupsClosed` 에 든다. `Normal` 로 등록한 창은 위에 얹혀 있어도 「팝업」이 아니다. 그 창의 열림/닫힘이 필요하면 그 창의 `IListener` 로 올려 받는다. 팝업 이벤트로 대신 잡지 않는다.
- Component (`BaseComponent` 상속): `PrefabAuto` 를 클래스에 static 선언, 풀링으로 생성/반환한다. [[CD UI 동적 로드]].
- 풀 반환 시 상태 초기화는 `IPoolable.OnDespawn()` 에서 한다(이벤트 구독 해제 필수).
- 프리팹 경로: Window 는 `Resources/UI/Windows|Popup/`, 공용 컴포넌트는 `Resources/UI/Common|Components/`, 패널은 `Resources/UI/Panel/`.
- 풀에 넣는 컴포넌트는 스크립트가 프리팹 루트에 있어야 한다. `PrefabPoolCore.CreateNew` 가 `instance.GetComponent<T>()` 로 루트만 본다. 자식에 달면 `CreateForUI` 가 조용히 null 을 주고 호출부가 NRE 로 죽는다. 콘솔에는 프리팹 이름만 나오고 어느 창이 죽었는지는 안 나온다.
