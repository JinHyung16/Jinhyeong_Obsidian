---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD UI 수명과 프레임

상위: [[CD UI 프레임워크]]

`OnEnable`, `OnDisable`, `Update`, `LateUpdate`, `FixedUpdate` 를 UI 클래스에 만들지 않는다. 예외는 「적용 경계」 의 `Awake`/`OnDestroy` 와 베이스 클래스의 `protected override` 다.

## 왜 금지인가

- `OnEnable`/`OnDisable` 은 `SetActive` 가 부수효과로 부른다. 화면을 잠깐 껐다 켠 것과 「닫았다 다시 열었다」가 구별이 안 되니, 여기에 정리 코드를 넣으면 의도치 않은 순간에 데이터가 날아간다(풀링 개체를 반납해 모드 전환마다 슬롯이 사라진 사고가 있었다). 실행 순서도 부모/자식 사이에 보장이 없다.
- `Update` 가 클래스마다 있으면 엔진이 개별 MonoBehaviour 를 매 프레임 호출한다. 몇 개가 도는지 한자리에서 셀 수 없고, 창이 닫혀 있어도 계속 돌고, 끄고 켜는 스위치가 없다.

## 프레임은 `IUpdate` / `IWindowUpdate` 로 받는다

| 대상 | 인터페이스 | 등록 |
|---|---|---|
| Management (`BaseManagement`) | `IUpdate`, `ILateUpdate` | `Initialize()`/`Dispose()` 가 자동으로 넣고 뺀다 (클래스에 붙이기만 하면 된다) |
| Window (`BaseWindow`) | `IWindowUpdate`(`OnUpdate`, `OnFixedUpdate`) | `WindowManagement` 가 열림/닫힘 상태 전이에서 자동으로 넣고 뺀다 |
| 그 아래 UI (Panel, View, Component) | `IUpdate`(`OnUpdate(float deltaTime)`) | 소유한 Window 가 `AddUpdate(...)` / `RemoveUpdate(...)` 로 넣고 뺀다 |

- 도는 곳은 `WindowManagement.Update()` 하나다. 여기서 두 목록을 순회한다. 몇 개가 도는지 셀 수 있고, 창이 닫히면 목록에서 빠져 비용이 0 이 된다.
- Panel 은 `WindowManagement` 를 직접 부르지 않는다([[CD UI 레이어 규칙]]). 등록은 Window 가 하고, Panel 이 제 자식 Panel 을 돌릴 때는 제 `OnUpdate` 안에서 자식의 `OnUpdate(deltaTime)` 를 부른다.
- `Time.deltaTime` 을 다시 읽지 않는다. 넘어온 `deltaTime` 을 쓴다.

```csharp
protected override void OnOpening()
{
    base.OnOpening();
    _wavePanel.Open();
    AddUpdate(_wavePanel);
}

protected override void OnClose()
{
    base.OnClose();
    RemoveUpdate(_wavePanel);
    _wavePanel.Close();
}
```

`CombatWindow` 가 패널 여러 개를 이 모양으로 넣고 뺀다.

## 연출이면 인터페이스도 필요 없다

매 프레임 도는 것이 「연출」(불꽃 깜빡임, 글로우, 스핀, 관성 스크롤)이면 `IUpdate` 가 아니라 `Tween.Loop` 다. 시작/끝이 있는 구간에서만 돌고 `SetLink(대상)` 으로 대상이 죽으면 알아서 빠지므로 등록/해제를 손으로 짝맞출 일이 없다. 상태 감시, 입력 대기, 게임 로직은 창/매니저 수명 내내 돌아야 하니 `IUpdate`/`IWindowUpdate` 다. 쓰는 법과 끊는 법은 [[CD UI 트윈]] 「시작하는 법」 이 든다.
