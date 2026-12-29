---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# UI 프레임워크

상위: [[CD 보관함 입구]], 카테고리: UI

호출 방향과 Window/Panel/Component 3계층, 셀 재활용.

## 요약

1. 호출 방향이 규칙이다. 하위 UI(Window/Panel/Component)는 Manager, Management 를 직접 부르지 않고 정적 Helper 만 읽는다. 위로 올릴 일은 `event`, 쓰기는 Management 가 받아 Manager 를 부른다.
2. 동적 생성은 `PrefabAuto` 한 줄이 전부다. `Instantiate`, `Resources.Load` 를 직접 부르지 않고, 꺼낸 것은 반드시 `Release` 한다.
3. UI 에 MonoBehaviour 콜백을 만들지 않는다. 프레임은 `IUpdate`/`IWindowUpdate`, 연출이면 `Tween.Loop`([[CD UI 트윈]]). 수명은 `Open()`/`Close()` 짝이다.

## 규칙

### 적용 경계

| 여기 | 저기 |
|---|---|
| 계층, 호출 방향, 수명, 풀링 | 크기, 배치, 색, 앵커, 폰트 [[CD 프리팹 규약]] |
| UI 어휘 (`Window`/`Popup`/`Panel`/`View`) | 월드 오브젝트 [[CD 월드 오브젝트]]. `~Visual` 이고 `Game.World` 다 |
| 스크롤 | 셀 재활용 [[CD 리사이클 스크롤]] |
| | 데이터 접근 형태(지역 변수로 한 번 받기) [[CD 정적 데이터 접근]] |
| | 이름, 멤버 순서, `static` [[CD 코드 컨벤션]] |

MonoBehaviour 콜백 예외 둘. `Awake`/`OnDestroy` 는 UI 에서도 쓴다(`[SerializeField]` 잡기, 구독/해제). `Selectable`, `Graphic`, `ScrollRect`, `UIBehaviour` 를 상속했을 때의 `protected override` 도 예외다(베이스가 선언한 가상 메서드라 안 부르면 UGUI 등록이 깨진다).

### 판단이 필요한 자리

| 갈림길 | 무엇을 보고 고르나 |
|---|---|
| 매 프레임 도는 것을 어디에 다나 | 연출이면 `Tween.Loop`, 상태 감시, 입력 대기, 로직이면 `IUpdate`/`IWindowUpdate`. [[CD UI 수명과 프레임]] |
| 새 컴포넌트 클래스를 만드나 | 기존 재사용 → 프리팹 변형 추가 → 그래도 안 되면 새 클래스. 프리팹 변형이 느는 건 괜찮고 클래스가 느는 게 비싸다 |
| 무엇을 컴포넌트로 빼나 | 「같은 껍데기가 두 번 이상 나오나」. 한 번만 나오는 줄은 그냥 자식 TMP |
| 개수가 데이터로 갈리는 줄 | 숨긴 원본을 `Instantiate` 로 복제하지 않는다. 컴포넌트 프리팹 + `PrefabAuto` + 소유 패널 셋이다. [[CD 템플릿 복제 금지]] |
| `PrefabAuto`, `IPoolable` 을 붙이나 | 동적으로 N개 찍기 시작할 때만. 프리팹에 박아 둔 인스턴스는 풀을 안 탄다 |
| 씬 풀인가 전역 풀인가 | 기본은 `PrefabAuto.Get`(씬 풀). 씬을 넘어 살아야 하는 것만 전역 풀 |
| 스크롤은 무엇을 쓰나 | [[CD 리사이클 스크롤]] |
| 매니저를 null 체크하나 | 안 한다. NRE 로 터지게 둔다. [[CD UI 레이어 규칙]] |

### CLAUDE.md 에서 옮긴 규칙과 근거

`CLAUDE.md` 는 이 절을 경로로만 가리킨다. 금칙(`!`), 기본값(`=`), 권고(`·`) 본문은 여기에만 있다.

| 등급 | 규칙 | 근거 |
|---|---|---|
| = | 하위 UI 에서 위로 올릴 일은 `event` 로 올린다. 쓰기는 Management 가 받아 Manager 를 부른다 |  |
| ! | 프리팹 안에 꺼 둔 틀을 두고 `Instantiate` 로 복제하지 않는다. 개수가 데이터로 갈리는 줄은 컴포넌트 프리팹 + `PrefabAuto` + 소유 패널 셋이다 | 복제본은 풀을 안 타서 여닫을수록 쌓이고, 그 위젯의 정본이 창 프리팹 안에 숨어 다른 화면이 쓰지 못한다 |
| ! | 창의 `WindowType` 정본은 Management 의 `RegisterWindow` 다. 프리팹 `_windowType` 은 `GetWindow` 가 덮는다 | 두 자리가 갈려도 둘 다 값이 있어 비어 보이지 않는다. 실측: 프리팹은 Joystick, 등록은 Toast 로 갈린 채 돈 창이 있었다 |
| ! | `Open(IListener)` 로 받은 리스너는 `OnClose` 에서 `null` 로 지운다. 반대로 `Awake`, `Init` 처럼 한 번만 도는 자리에서 받았으면 닫을 때 지우지 않는다 | 한 번만 받는 것을 지우면 다시 열 때 리스너가 비어 NRE 다. 실측: `Open` 에서 받고 안 지우던 창이 21장이었다 |

## 실패 신호

| 증상 | 원인 |
|---|---|
| 모드 전환마다 슬롯이 사라진다 | `OnDisable` 에 정리를 넣었다. `SetActive` 가 부수효과로 부르므로 「잠깐 껐다」와 「닫았다」가 구별되지 않는다 |
| 목록이 조용히 빈다. 콘솔도 조용하다 | `PrefabAuto` 가 없는 경로를 물어 `CreateForUI` 가 null 을 주고 호출부의 `if (row == null) continue;` 가 삼켰다 |
| `PrefabLoader: xxx is not from pool. Destroyed.` | `Instantiate` 로 우회했다. 풀링이 통째로 무의미해진다 |
| 창을 여닫을수록 자식이 쌓인다 | 숨긴 템플릿을 `Instantiate` 로 복제하고 반납하는 자리가 없다 |
| 꺼 둔 자식이 프리팹에 하나 더 있다 | 템플릿 복제다. 컴포넌트 프리팹으로 빼야 한다 |
| 첫 조작이 반대로 돈다 | `Open()` 에서 초기 상태를 안 적용해 프리팹에 그려 둔 모습과 코드 기본값이 어긋났다 |
| 개체가 샌다 | `Close`/`Refresh` 에 `Release` 짝이 없다. 다시 그릴 때는 전부 Release → 다시 Create |
| 구독이 쌓인다 | `OnDespawn` 에서 `event` 를 안 끊었다. 셀 이벤트는 `-=` 후 `+=` |
| 이름으로 찾는 게 안 된다 | 풀에서 나온 개체 이름은 항상 프리팹 이름이다(`CreateNew` 가 되돌린다). `SetData` 때마다 다시 세팅한다 |
| 대상이 꺼졌는데 트윈이 계속 돈다 | `Close()` 에서 `Kill()` 을 안 했다 |
| 레이아웃이 두 곳으로 갈린다 | 패널이 형제 패널의 `sizeDelta` 를 직접 고쳤다 |
| 재활용된 셀이 옛 항목의 색을 들고 나온다 | 색을 칠한 뒤에 `interactable` 을 껐다. `CButton` 이 그때 잡아 둔 원본이 옛 항목 것이라, 다음에 켤 때 그 색이 복원된다. `interactable = true` 로 먼저 되돌리고 → 칠하고 → 마지막에 끈다 ([[버튼 비활성 색]]) |
| 비활성 카드의 안쪽 판이 밝은 회색이 된다 | 그 면을 `CButton._innerPlates` 에 안 물렸다. 판으로 안 넘긴 `Graphic` 은 전부 글자색을 받는다 |
| 비활성 버튼이 화면마다 다르게 흐리다 | 그 프리팹이 `Transition: ColorTint` 에 유니티 기본 `disabledColor (200,200,200, α128)` 을 달고 있다. 흰색(항등)으로 바꾼다 |

스크롤 셀 증상(데이터소스 미연결, `_cellPrefab` 미연결, 스크롤 위치, `RefreshVisibleCells`, 그리드 풀링의 `OnDespawn`, LayoutGroup 충돌)은 [[CD 리사이클 스크롤]] 「실패 신호」 가 든다.

## 설계

- [[CD UI 레이어 규칙]]: 레이어 규칙 (호출 방향)
- [[CD UI 창 패널 컴포넌트 세 층]]: 창, 패널, 컴포넌트 세 층
- [[CD 재화 바 소유]]
- [[CD UI 컴포넌트 설계 원칙]]
- [[CD 템플릿 복제 금지]]: 템플릿 복제를 쓰지 않는다
- [[CD UI 동적 로드]]
- [[CD UI 수명과 프레임]]
- [[CD Open 과 Close 짝]]: `Open()` 했으면 `Close()` 가 있어야 한다

## 갈래

| 낱장 | 무엇 |
|---|---|
| [[CD UI 트윈]] | 코드 연출 수단 `Tween`, 끊는 법 |
| [[CD 툴팁 팝업]] | 누른 자리에 뜨는 창, `SafeArea` 클램프 |
| [[CD 화면 정보량]] | 무엇을 안 낼 것인가, 중복 표시, 상주 안내 문구, 판 안의 버튼 |
| [[CD 리사이클 스크롤]] | 셀 재활용, `UIFramework/Scroll/` |
