---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-11-05
---

# CD 템플릿 복제 금지

상위: [[CD UI 프레임워크]]

템플릿 복제를 쓰지 않는다.

프리팹 안에 꺼 둔 원본을 하나 두고 `Instantiate` 로 복제하는 모양을 만들지 않는다.

```csharp
[SerializeField] private Image _dashTemplate;
var dash = Instantiate(_dashTemplate, _dashRoot);
```

왜 안 되나.

| | |
|---|---|
| 풀을 안 탄다 | 복제본은 `PrefabLoader` 가 모르므로 반납이 없다. 창을 여닫을수록 자식이 쌓인다 |
| 정본이 숨는다 | 그 위젯의 크기, 색, 아트가 이 창 프리팹 안에만 있다. 다른 화면이 같은 눈금을 쓰려면 손으로 다시 만든다 |
| 꺼 둔 자식이 남는다 | 프리팹을 열면 안 쓰는 자식이 하나 더 보인다. [[CD 프리팹 함정]] 의 「꺼진 오브젝트」와 구별되지 않는다 |
| 편집이 코드로 샌다 | 개수, 간격, 색을 고치려면 창 스크립트를 열어야 한다 |

대신 셋으로 가른다.

1. 컴포넌트 프리팹: 위젯 한 장. `Resources/UI/Components/<이름>Component`, `PrefabAuto` + `IPoolable`
2. 소유 패널: 줄을 가진 `BasePanel`. `SetData(개수, …)` 로 받아 모자라면 꺼내고 남으면 반납한다
3. 창: 패널에게 데이터만 넘긴다. 개수도 자리도 모른다

```csharp
public class SegmentGaugePanel : BasePanel
{
    [SerializeField] private RectTransform _root;
    private readonly List<GaugeSegmentComponent> _segments = new List<GaugeSegmentComponent>(10);

    public void SetData(int count, int filled) { … }
    public void Close() { … }
}
```

창은 `Close()` 에서 패널의 `Close()` 를 부른다([[CD Open 과 Close 짝]] 1번). 스프라이트 없는 흰 사각형을 복제해 깔면 [[CD 프리팹 규약]] 「`Source Image` 를 비우고 색만 채우지 않는다」도 같이 어긴다.
