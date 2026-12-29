---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD UI 레이어 규칙

상위: [[CD UI 프레임워크]]

호출 방향.

```
Manager (Game.System, 순수 로직)  ←→  Management (Game.UI, Window 조종)   ← 서로 호출 가능
        ↑ 직접 호출 금지                    ↑ 직접 호출 금지
Window / Panel / Component (하위 UI) ──→ Helper (Scripts/Helper, 정적 클래스)만 호출 가능
```

- 하위 UI(Window/Panel/Component)는 `GameManager` / `XxxManager` / `XxxManagement` 를 직접 호출하지 않는다.
- 하위 UI 의 데이터 조회는 `Scripts/Helper` 의 정적 Helper(`CurrencyHelper`, `DifficultyHelper`, `UIFormat` 등)를 경유한다. Helper 는 읽기 전용이다.
- 하위 UI 에서 위로 올릴 일은 `event` 로 올린다. 처리(쓰기/상태 변경)는 Management 가 받아 Manager 를 호출한다. 예: `StageInfoPopup.OnSortieClicked` 를 `LobbyManagement.HandleStageInfoSortie` 가 구독한다(`-=` 후 `+=`).
- 매니저를 null 체크하지 않는다. 전 매니저는 `GameManager.Bootstrap()` 이 한 번에 만든다. 없으면 버그고, 조용히 `0`/`null` 을 돌려주는 방어는 버그를 숨긴다. NRE 로 터지게 둔다. UI 가 부트 전에 뜨는 상황은 `IsBootstrapped` 로 거른다. 그건 상태 게이트지 null 방어가 아니다.
- 매니저 안에 다른 매니저를 필드/프로퍼티로 선언하지 않는다. `private SaveManager SaveMgr => GameManager.Instance.SaveMgr;` 가 금지 형태다. 쓰는 메서드 안에서 `var gm = GameManager.Instance;` 로 받아 쓴다. 이벤트 구독을 해제해야 하는 캐시 필드는 예외다(구독/해제 쌍을 위해 든 것은 수명 관리지 접근 편의가 아니다).
- 통과 프로퍼티를 만들지 않는다. `private float Threshold => GameRoot.Instance.XxxContainer.Data.Threshold;`, `.Data` 전체를 돌려주는 `private static XxxStyleData Style => GameRoot.Instance.XxxContainer.Data;` 가 금지 형태다. 필드처럼 보이는데 읽을 때마다 싱글턴 두 번 + 사전 조회를 탄다(실측 305ns, 지역 변수 5ns, `GetByConfigPath` 까지 끼면 1.34µs). [[CD 정적 데이터 접근]] 대로 쓰는 메서드 맨 위에서 `.Data` 를 지역 변수로 한 번 받는다. 지역 변수 이름은 표 이름 그대로 첫 글자만 소문자다(UI 는 `ui`).
  - 필드 초기화(`private XxxData _data = GameRoot.Instance.XxxContainer.Data;`)도 쓰지 않는다. 컴포넌트가 만들어질 때 돌아 데이터가 실리기 전일 수 있고, 재로드 뒤 낡은 행을 붙든다.
  - 매니저가 DB 값을 그대로 내보내는 공개 게터도 두지 않고 호출처가 표를 직접 읽게 한다. 매니저 게터는 계산이 들어갈 때만 둔다. UI 가 표를 읽는 공용 자리는 Helper 다.
  - 값이 설정 시점에만 바뀌는 화면은 그때 한 번 풀어 필드에 담는다.
  - 넘기기 전 diff 에서 클래스 수준의 `=> GameRoot.Instance` 와 `= GameRoot.Instance` 가 0 인지 grep 한다.
- 다른 매니저를 경유해 세이브를 읽지 않는다. 단순 통과 메서드를 거치지 말고 `gm.SaveMgr.GetXxx(...)` 를 직접 부른다. 통과 계층이 하나 늘 때마다 null 방어와 폴백이 따라 붙는다.
- 패널이 형제 패널의 `RectTransform` 을 직접 고치지 않는다. 자기 구획만 바꾸고 남는 높이는 부모 레이아웃이 나눠 준다. [[CD 프리팹 규약]] 「픽셀을 하드코딩하지 않는다」 가 금지하는 바로 그 형태다.

---
