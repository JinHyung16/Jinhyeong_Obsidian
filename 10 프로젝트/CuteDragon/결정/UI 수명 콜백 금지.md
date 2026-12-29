---
층: 결정
tags: [계통/UI]
상태: 확정
갱신: 2026-11-24
결정일: 2026-09-15
---

# UI 수명 콜백 금지

결론: UI 클래스에 OnEnable, Update 같은 유니티 콜백을 두지 않고 프레임과 수명은 프레임워크가 준다.

규칙 본문과 예외는 [[CD UI 수명과 프레임]] 이 든다.

## 무엇을 정했나

UI 클래스에 `OnEnable`, `OnDisable`, `Update`, `LateUpdate`, `FixedUpdate` 를 만들지 않는다. 프레임은 `IUpdate`(하위 UI), `IWindowUpdate`(Window)로 받고 도는 곳은 `WindowManagement.Update()` 하나다. 수명은 `Open()`/`Close()` 짝이다.

## 무엇을 버렸나

유니티 표준 수명과 클래스마다의 프레임 콜백.

## 왜

1. `OnEnable`/`OnDisable` 은 `SetActive` 가 부수효과로 부른다. 화면을 잠깐 껐다 켠 것과 닫았다 다시 열었다가 구별이 안 되니 여기에 정리 코드를 넣으면 의도치 않은 순간에 데이터가 날아간다. 패널의 `OnDisable` 이 무기 슬롯을 반납해 모드 전환마다 슬롯이 사라진 사고가 있었다. 부모, 자식 실행 순서도 보장이 없다.
2. `Update` 가 클래스마다 있으면 몇 개가 도는지 한자리에서 셀 수 없고, 창이 닫혀 있어도 계속 돌고, 끄고 켜는 스위치가 없다.

## 뒤집으려면

프레임워크가 못 받는 수명 신호가 생겨야 한다.

## 실패 신호

지금 코드에 이 금지를 어기는 곳이 남아 있다(2026-11-24 사용자 확인: 규칙은 두고 코드를 정리한다). `CombatPowerComponent`, `ElpisCardComponent`, `DungeonWindow`, `ElpisWindow`, `HeadquartersWindow`, `OpeningWindow`, `WavePanel` 과 `RevivePopup` 에 붙은 `UIPulse`.

관련: [[CD 코드 컨벤션]]
