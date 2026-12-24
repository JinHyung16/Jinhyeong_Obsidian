---
tags: [계통/UI]
---

# UI 동적 로드와 풀

상위: [[UI 프레임워크]]

컴포넌트가 프리팹 경로를 `static readonly` 로 하나 들고 그걸로 꺼내고 되돌린다. 아래는 자체 풀 래퍼의 모양이다.

```csharp
public class RewardRow : BaseComponent, IPoolable
{
    public static readonly UIPool<RewardRow> Pool = new UIPool<RewardRow>("UI/Components/RewardRow");
}

// 꺼내기: 풀에서 꺼내 부모에 붙이고 위치 초기화, 활성화
var row = RewardRow.Pool.CreateForUI(parent);
// 반납: OnDespawn() → 비활성 → 풀 루트
RewardRow.Pool.Release(row);
```

- 경로는 코드 한 곳에만 산다. 풀이 비었을 때만 로드 + `Instantiate` 한다.
- `Instantiate` 로 우회하지 않는다. 풀이 모르는 개체는 반납 때 파괴되고 풀링이 무의미해진다.
- 꺼낸 것은 반드시 되돌린다. 다시 그릴 때는 전부 반납 → 다시 생성.
- `OnDespawn` 에서 `event` 를 끊는다. 같은 인스턴스가 다시 나오므로 구독이 쌓인다. 버튼 베이스 클래스가 여기서 끊으면 상속으로 따라온다.
- 풀에서 나온 개체 이름을 믿지 않는다. 풀이 이름을 프리팹 이름으로 되돌린다면, 이름으로 찾아야 하는 개체(튜토리얼 대상 등)는 `SetData` 때마다 이름을 다시 세팅한다.
- 프리팹에 박아 둔 중첩 인스턴스는 부모와 함께 살고 죽으므로 반납 대상이 아니다. 그 자식의 `event` 는 부모가 정리한다.
