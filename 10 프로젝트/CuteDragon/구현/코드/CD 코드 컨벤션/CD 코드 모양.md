---
층: 방법
tags: [계통/코드]
상태: 확정
갱신: 2026-09-07
---

# CD 코드 모양

상위: [[CD 코드 컨벤션]]

- 클래스 멤버는 public → protected → private 순서로 정리한다.
- 인스턴스 필드에 `readonly` 를 붙이지 않는다. 컴파일 타임 재대입 금지 표시일 뿐 런타임 효과가 없는(성능 득실 0) 스타일 수식어다. `private Dictionary<string, SkillTree> _trees = new Dictionary<string, SkillTree>();` 처럼 쓴다. `static readonly` 는 [[CD UI 프레임워크]] 「UI 프레임워크」 의 `WindowKey`/`PrefabAuto` 키가 이 형태다.
- for 문 인덱스는 `i` → `j` → `k` 다. 중첩 순서대로 쓰고, `qi`, `ki`, `ti`, `fi` 처럼 무엇의 약자인지 알 수 없는 두 글자 변수를 쓰지 않는다. 의미가 있는 값이면 온전한 이름을 준다.
- 자료구조 타입의 필드, 프로퍼티는 이름 끝에 그 자료구조를 적는다. 무엇이 들었는지(단수) + 자료구조다. `Dictionary`, `IReadOnlyDictionary` 는 `Dict`, `List`, `IReadOnlyList` 는 `List`, `HashSet` 은 `Set`, `Queue`, `Stack` 은 그대로, 배열은 `Array` 다. 사전은 키가 무엇인지 이름에 넣는다. `_byKind` 가 아니라 `_kindTypeDict`, `_enemies` 가 아니라 `_enemyList`. 지역 변수와 매개변수는 대상이 아니다. 이름을 바꿀 때 저장되는 이름은 따로 지킨다. 유니티 직렬화 필드는 에셋을 다시 직렬화해 키를 옮기고, 세이브 JSON 은 `[JsonProperty("옛 이름")]` 으로 키를 지킨다.
- for 문 머리는 `for(int i = 0; i < count; ++i)` 다. `for` 와 괄호를 붙이고, 괄호 안에 `var` 를 쓰지 않고 타입을 적으며, 증감은 전위(`++i`, `--i`)다.
- 네임스페이스는 점 표기다: `Game.Core`(코어/GameRoot), `Game.System`(Manager), `Game.UIFramework`(프레임워크), `Game.DataLoader`(데이터), `Game.UI`(게임 UI), `Game.World`(월드 오브젝트), `Game.Combat`(전투), `Game.Condition`(조건식), `Game.Utility`(유틸). `Game_Xxx` 언더스코어형은 쓰지 않는다. enum 은 `namespace Game` 바로 아래다.
- null 체크는 `== false` / `== null` 명시 스타일을 따른다.
- 받은 인터페이스의 멤버는 명시적으로 구현한다. `void IUpdate.OnUpdate(float deltaTime)`, `void ILanguageRefresh.RefreshLanguage()` 처럼 접근자 없이 인터페이스 이름을 붙인다. 그 멤버는 인터페이스로만 불린다는 것이 선언에 드러나고, 같은 이름의 공개 메서드와 헷갈리지 않는다. 구체 타입으로 부르던 자리는 인터페이스로 받게 고친다. 예외 셋: 클래스 자신의 공개 API 가 인터페이스와 겹치는 프레임워크 기반(`BaseWindow` 의 `IBaseWindow`, `WindowController`, `WindowRegistry`, `RecyclableScrollBase`, `DataContainer`), `virtual`/`override` 멤버, `Generated/` 클래스와 관례상 공개가 맞는 `IEquatable<T>.Equals`, `IEqualityComparer<T>`, `IEnumerator`.
- UI 클래스의 `OnEnable`, `OnDisable`, `Update`, `LateUpdate`, `FixedUpdate` 금지와 `Open()`/`Close()` 짝은 [[CD UI 수명과 프레임]] 이 든다. `Awake`/`OnDestroy` 는 UI 에서도 예외로 쓴다.
- 문서는 ~다 평서체 간결형으로 쓴다.
