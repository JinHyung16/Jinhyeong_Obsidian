---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# PrefabAuto 로 컴포넌트 만들기

상위: [UIFramework - Component](UIFramework%20-%20Component.md)

## 요약

- `PrefabAuto` 를 클래스에 static 으로 선언한다.
- 생성은 `CreateForUI`, 반환은 `Release` 다.
- 리스트성 UI 는 런타임에 만든다.

## 규칙

- 리스트성 UI 는 런타임에 만든다. 인스펙터에 미리 두지 않는다. 이유: 행 수가 데이터로 갈린다. 박으면 원본과 다른 수가 고정된다.
- 반환(`Release`)을 생성 지점마다 짝지어 확인한다. 이유: 짝이 없으면 풀이 의미가 없다.
- `OnDespawn` 에서 상태를 초기화한다. 이유: 구독이 남으면 다음 사용처에서 두 번 불린다.
- UI 는 `CreateForUI` 를 쓴다. 이유: `RectTransform` 기준으로 붙고 anchoredPosition 을 리셋한다.

## 설계

```csharp
public class ItemComponent : BaseComponent, IPoolable
{
    public static readonly PrefabAuto<ItemComponent> AutoV1 =
        PrefabAuto.Get<ItemComponent>("UI/Components/ItemComponent_V1");

    public void SetData(Sprite icon, string name, int count) { … }   // 외부가 런타임에 주입

    public void OnSpawn() { }
    public void OnDespawn()                     // 이벤트 구독 해제 필수
    {
        OnClicked = null;
        _icon.sprite = null;
    }
}
```

```csharp
var comp = ItemComponent.AutoV1.CreateForUI(parent);   // 생성 (UI 는 CreateForUI)
ItemComponent.AutoV1.Release(comp);                    // 반환
```
