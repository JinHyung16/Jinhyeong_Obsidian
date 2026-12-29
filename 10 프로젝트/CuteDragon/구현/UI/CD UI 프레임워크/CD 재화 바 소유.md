---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD 재화 바 소유

상위: [[CD UI 프레임워크]]

상시 바를 창이 갈아 끼운다

바는 하나뿐이다. `LobbyMenuWindow`(`Passive`) 프리팹이 `CurrencyBarPanel` 을 들고 있고, 로비 계열 화면(`ILobbyMenuWindow` 를 구현한 창) 내내 그것이 떠 있다. 창 프리팹 안에 재화 바를 또 넣지 않는다. 화면마다 바가 둘이 되면 안 된다.

무엇을 세울지는 창이 선언하고 그 창의 Management 가 올린다.

```csharp
public class ElpisWindow : BaseWindow, ICurrencyBarOwner
{
    [SerializeField] private List<CurrencyType> _currencyTypeList = new List<CurrencyType>();
    IReadOnlyList<CurrencyType> ICurrencyBarOwner.CurrencyTypeList => _currencyTypeList;
}
```

`ElpisManagement` 는 창을 연 직후 올린다.

```csharp
window.Open(this);
Get<LobbyManagement>()?.ShowCurrencies(window);
```

- 비어 있으면 `CurrencyData.Visible` 인 재화 전부를 `Order` 순으로 낸다. 몇 개만 보일 화면만 채운다. 채운 목록은 넘긴 순서대로 놓이므로 같은 재화는 화면마다 같은 순서로 넘긴다(`CurrencyHelper.InRequestedOrder`).
- 밴드 안의 창은 전부 올려야 한다. 안 올리면 앞 화면의 좁은 구성이 그대로 남는다.
- `LobbyManagement.ShowCurrencies` 는 목록을 남겨 두고 바가 열릴 때 다시 적용한다. 창이 바를 여는 시점과 자기 통화 목록을 올리는 시점의 순서가 정해져 있지 않아서, 바가 열리기 전에 올라온 요청이 버려지면 안 된다. 순서와 무관하게 같은 결과로 수렴한다.
