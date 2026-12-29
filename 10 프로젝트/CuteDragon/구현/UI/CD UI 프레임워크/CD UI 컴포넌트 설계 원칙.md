---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD UI 컴포넌트 설계 원칙

상위: [[CD UI 프레임워크]]

- 가장 작은 공용 컴포넌트를 만들고, 용도별로 프리팹만 감싼다. 순서: 기존 컴포넌트 재사용 → 프리팹 변형 추가 → 그래도 안 되면 새 클래스.
- 리스트성 UI 는 동적 생성. 인스펙터에 행을 미리 박아두지 않고 PrefabAuto 로 만든다. 단, 행 프리팹 자체는 손으로 만든다([[CD 코드로 프리팹 조립 금지]]).
- UI 는 표기만 한다. DB id 를 인스펙터에 적어두지 않는다. 외부(Management)가 id 와 표기 정보를 `SetData(...)` 로 런타임 주입하고, UI 는 받은 것을 그대로 보여준다.
- 무엇을 컴포넌트로 뺄지는 「같은 껍데기가 두 번 이상 나오나」로 정한다. 디자인에서 껍데기가 겹치는 칸이 둘 이상이면 그게 컴포넌트다. 한 번만 나오는 줄은 그냥 자식 TMP 로 둔다. 창 한 장을 블록으로 자르는 법은 [[CD 팝업 카드 규격]].
- 프리팹에 박아 둔 인스턴스는 풀을 안 타므로 `PrefabAuto` 도 `IPoolable` 도 안 붙인다. 동적으로 N개 찍기 시작할 때 붙인다([[CD UI 동적 로드]]).
- 여러 Graphic 의 색, 알파, 켜짐을 상태마다 바꾸는 것은 키 리스트로 묶는다. `Game.Utility.UIChangeComponent<TObj,TValue>` 계열(`UIEnableController`, `UIAlphaList`, `UIColorList`(Color 값), `UIConfigColorList`(ColorType 값), `UIMaterialList`, `UIScaleList`)을 프리팹에 붙여 대상과 값을 인스펙터에 묶고, 코드는 `Set("키")`, `Fade("키", 초)` 만 부른다. `Graphic[]`, `Image[]` 필드 + `float[]`, `Color` 캐시 + 반복문으로 짜지 않고, 프리팹 계층을 바꿔(CanvasGroup 묶음 등) 풀지도 않는다. 기반 클래스는 `Game.Utility` 하나뿐이다. 원형은 `C:\Project\dfw-client-main` 의 `UIChangeComponent`, `UIColorList` 다. 프리팹이 값을 들면 `[SerializeField]` 기본값을 지우고 `[FormerlySerializedAs]` 는 남기지 않는다. 사용자가 기존 프레임워크와 다른 코드가 늘어나는 데 불만이 컸고, 계층 변경은 「더 피곤해지는 방향」 이라 했다. UI 코드를 고치기 전에 dfw-client-main 과 이 프로젝트의 프레임워크 컴포넌트부터 찾는다.
