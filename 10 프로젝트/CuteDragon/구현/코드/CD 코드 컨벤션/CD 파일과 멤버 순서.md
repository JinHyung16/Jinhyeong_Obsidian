---
층: 방법
tags: [계통/코드]
상태: 확정
갱신: 2026-09-07
---

# CD 파일과 멤버 순서

상위: [[CD 코드 컨벤션]]

새로 쓸 때 이 순서를 그대로 따른다.

```
namespace
    public struct XxxEntry
    public class XxxWindow
        public static readonly WindowKey<Xxx> Key
        public interface IListener
        [SerializeField] 필드
        private 필드
        public event / 프로퍼티
        Awake / OnClose / OnSpawn / OnDespawn
        public API (Open, SetData, Refresh)
        private 헬퍼
```

- 엔트리 `struct` 는 클래스 밖, 파일 위에 둔다. 키는 `WindowKey<T> Key` 또는 `PrefabAuto<T> Auto` 다.
- `Awake`, `OnClose`, `IPoolable` 구현은 접근 제한자와 무관하게 필드 바로 다음에 온다. `public` 이 위라는 규칙보다 「수명, 정리 먼저」가 앞선다.

## 필드 사이에 빈 줄을 넣지 않는다

`[SerializeField]` 묶음과 `private` 묶음이 바뀔 때만 빈 줄을 넣는다. 필드마다 빈 줄을 두면 한 화면에 안 들어오고 무엇이 묶인 건지 안 보인다.

```csharp
[SerializeField] private Image _art;
[SerializeField] private TMP_Text _title;
[SerializeField] private TMP_Text _limit;

private List<ShopRewardComponent> _rewardList = new List<ShopRewardComponent>(6);
private int _id;
```

## null 체크는 guard clause 로 위에 뺀다

```csharp
public void SetIcon(Sprite sprite)
{
    if (_icon == null)
    {
        return;
    }
    _icon.sprite = sprite;
}
```

본문을 `if (_icon != null) { ... }` 로 감싸면 본문이 한 단 들어가고 뒤에 무엇이 더 오는지 안 보인다. 여러 위젯을 건드리는 메서드는 마지막 하나만 guard 로 빼고 앞은 `!= null` 로 둔다. 중간에 `return` 하면 뒤 위젯이 안 채워진다.
