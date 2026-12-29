---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-05
---

# CD 공통 프리팹 목록과 재사용

상위: [[CD 공통 프리팹 재사용]]

새 컴포넌트를 「빈 GameObject + Image + TextMeshProUGUI」로 조립하기 시작했다면 이미 틀렸다.
폰트, 머티리얼, 눌림 연출, `IPoolable` 배선을 전부 손으로 다시 쓰게 되고 그 중 몇 개는 빠뜨린다.
먼저 아래 표에서 고르고, 없을 때만 새로 만든다.

버튼 프리팹의 단위는 「모양」이 아니라 「의미」다 ([[CD 프리팹 규약]]). `Button_Label`, `Button_Icon`,
`Button_Icon_Label` 같은 모양 프리팹은 폐기했다. 각 의미 프리팹은 독립 복사본이고,
`ConfirmButton` 을 고칠 때 `CancelButton` 이 따라 바뀌면 그게 사고다. 면 색은 역할마다 [[옛 버튼 역할별 면 색]] 과 [[CD 버튼 종류별 색]] 이 든다.

| 프리팹 (`Resources/UI/Buttons/`) | 의미 | 크기 |
|---|---|---|
| `ConfirmButton` | 확인, 닫기 (팝업 하단) | 240x70 |
| `CancelButton` | 취소, 뒤로 | 240x70 |
| `SelectButton` | 중립 보조 (장착, 모드 전환, 시트 선택지) | 240x70 |
| `ActionButton` | 화면의 주 동작 (출격, 업그레이드, 다음, 수령) | 240x70 |
| `SkipButton` | 건너뛰기 | 240x70 |
| `PriceButton` | 상점 가격 (`Icon` + `Label`) | 240x70 |
| `DangerButton` | 파괴, 포기, 해제 | 240x70 |
| `PrimaryButton` | 화면의 강조 주 동작, 솔리드 채움, 프레임 없음 | 240x70 |
| `CloseButton` | 우상단 X | 88x88 |
| `MenuButton` | 메뉴, 하위 화면 진입, 아이콘 위 / 라벨 아래 세로 2단 | 120x120 |
| `GachaButton` | 재화를 내고 뽑는다. 2줄(라벨 위 / `Cost` 행 아래) | 240x120 |
| `ArrowButton`, `RatesButton`, `PauseButton`, `SelectorButton` | 한 화면 전용 | |
| `TabButton_Label` (`Common/`) | 탭 | |

버튼에는 `CButton` 하나만 붙는다. 쓰는 쪽이 `CButton` 필드와 `TMP_Text`(, `Image`) 필드를 각각 잡고
`onClick.AddListener`, `label.SetText`, `interactable` 을 직접 부른다. 눌림, 비활성 회색조는 `CButton` 이 갖는다.
비활성 색과 `_innerPlates`(카드 안쪽 판, 잠금 가림막) 연결은 [[버튼 비활성 색]] 이 든다.

아이콘+라벨은 프리팹을 새로 만들지 않는다. 모양 이름(`IconTextButton` 류)은 위 원칙에 어긋난다.
아이콘이 필요한 의미 프리팹(`PriceButton`, `MenuButton`, `GachaButton`, `SelectorButton`)은 `Icon` 슬롯을 든다.
인스턴스에서 바꾸는 것은 스프라이트까지다(색은 아니다). 슬롯이 없는 의미 프리팹에 아이콘이 필요해지면 복제하지 말고 그 프리팹에 슬롯을 더해 공용을 넓힌다.
