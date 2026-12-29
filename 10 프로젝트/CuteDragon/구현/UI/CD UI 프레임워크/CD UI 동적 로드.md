---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD UI 동적 로드

상위: [[CD UI 프레임워크]]

`PrefabAuto` 한 줄이 전부다

`Instantiate` 도 `Resources.Load` 도 직접 부르지 않는다. 컴포넌트가 자기 프리팹 경로를 `static readonly` 로 하나 들고, 그걸로 꺼내고 되돌린다.

```csharp
public class ShopRewardComponent : BaseComponent, IPoolable
{
    public static readonly PrefabAuto<ShopRewardComponent> Auto =
        PrefabAuto.Get<ShopRewardComponent>("UI/Components/ShopRewardComponent");
}
```

| 부르는 것 | 하는 일 |
|---|---|
| `Auto.CreateForUI(parent)` | 풀에서 꺼내 부모에 붙이고 `ResetAnchoredPos()`, 활성화한다 |
| `Auto.Release(comp)` | `OnDespawn()` → 비활성 → 풀 루트로 반납 |

뒷단은 `PrefabLoader` → `ScenePrefabPool` / `GlobalPrefabPool` → `PrefabPoolCore` 이고, 없을 때만 `Resources.Load(path)` + `Instantiate` 한다. 그래서 경로는 `Resources` 기준 상대경로, 확장자 없음이고 코드 한 곳에만 산다.

## 씬 풀, 전역 풀

| 만드는 법 | 풀 | 언제 |
|---|---|---|
| `PrefabAuto.Get<T>(path)` | `ScenePrefabPool` | 기본. 씬이 바뀌면 같이 사라진다 |
| `new PrefabAuto<T>(path, true)` | `GlobalPrefabPool` | 씬을 넘어 살아야 하는 것만 |

## 지켜야 하는 것

- `Instantiate` 로 우회하지 않는다. 풀이 모르는 개체를 `Release` 하면 `PrefabLoader: xxx is not from pool. Destroyed.` 경고를 내고 그냥 파괴된다. 풀링이 통째로 무의미해진다.
- 꺼낸 것은 반드시 되돌린다. `Close`/`Refresh` 에서 `Release` 하는 짝이 없으면 개체가 샌다. 리스트를 다시 그릴 때는 먼저 전부 Release → 다시 Create 다.
- `IPoolable.OnDespawn` 에서 `event` 를 끊는다. 같은 인스턴스가 다시 나오므로 구독이 쌓인다. `BaseButtonComponent` 는 `OnClicked = null` 을 거기서 한다. 상속하면 공짜로 따라온다.
- 이름을 믿지 않는다. `PrefabPoolCore.CreateNew` 가 `instance.name = prefab.name` 으로 되돌리므로 풀에서 나온 개체 이름은 항상 프리팹 이름이다. 이름으로 찾아야 하면(온보딩 스포트라이트 경로 등) `SetData` 때마다 다시 세팅한다(`LobbyMenuPanel` 의 `LobbyMenu_<타입>` 이 그 자리다).
- 프리팹에 박아 둔 자식 위젯은 풀을 안 탄다. 중첩 프리팹 인스턴스는 부모와 함께 살고 죽으므로 `Auto.Release` 대상이 아니다. 그 자식의 `event` 는 부모가 정리한다.
