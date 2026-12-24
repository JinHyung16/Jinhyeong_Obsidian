---
tags: [계통/UI]
---

# UI 수명과 프레임

상위: [[UI 프레임워크]]

`OnEnable`, `OnDisable`, `Update`, `LateUpdate`, `FixedUpdate` 를 UI 클래스에 만들지 않는다.

- `OnEnable`/`OnDisable` 은 `SetActive` 가 부수효과로 부른다. 잠깐 껐다 켠 것과 닫았다 연 것이 구별되지 않아 정리 코드를 넣으면 의도치 않은 순간에 데이터가 날아간다. 부모/자식 사이 실행 순서도 보장이 없다.
- 클래스마다 `Update` 가 있으면 몇 개가 도는지 셀 수 없고, 창이 닫혀도 돌고, 끄고 켜는 스위치가 없다.

| 대상 | 방식 | 등록 |
|---|---|---|
| 화면 컨트롤러 | `IUpdate`, `ILateUpdate` | 초기화/해제 때 자동으로 넣고 뺀다 |
| Window | `IWindowUpdate` | 창 관리자가 열림/닫힘 전이에서 자동으로 넣고 뺀다 |
| Panel, View, Component | `IUpdate`(`OnUpdate(float deltaTime)`) | 소유 Window 가 넣고 뺀다 |

- 도는 곳은 창 관리자의 `Update()` 하나다. 창이 닫히면 목록에서 빠져 비용이 0 이다.
- Panel 은 창 관리자를 직접 부르지 않는다. 자식 Panel 은 제 `OnUpdate` 안에서 자식의 `OnUpdate(deltaTime)` 를 부른다.
- `Time.deltaTime` 을 다시 읽지 않고 넘어온 값을 쓴다.

```csharp
protected override void OnOpening()
{
    base.OnOpening();
    _timerPanel.Open();
    AddUpdate(_timerPanel);
}

protected override void OnClose()
{
    base.OnClose();
    RemoveUpdate(_timerPanel);
    _timerPanel.Close();
}
```

연출(깜빡임, 글로우, 스핀, 관성 스크롤)이면 인터페이스 대신 트윈 루프를 쓴다. 대상 수명에 묶으면 등록/해제를 손으로 짝맞출 일이 없다([[UI 트윈]]). 상태 감시, 입력 대기, 로직은 업데이트 인터페이스다.
