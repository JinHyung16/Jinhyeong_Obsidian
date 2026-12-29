---
층: 방법
tags: [계통/UI]
상태: 확정
갱신: 2026-09-17
---

# 리사이클 스크롤

상위: [[CD UI 프레임워크]], 카테고리: UI

## 요약

둘 중 하나를 고르고 겹쳐 쓰지 않는다.

셀 높이의 정본은 데이터소스다. 프리팹이 들면 셀이 겹치거나 빈칸이 난다.

데이터소스나 `_cellPrefab` 이 비면 에디터는 정상이고 런타임만 깨진다.

## 규칙

| 등급  | 규칙                                                                                   | 근거                                                |
| --- | ------------------------------------------------------------------------------------ | ------------------------------------------------- |
| !   | 둘(`RecyclableGrid`, `RecyclablePlane`) 중 하나만 고른다. 겹쳐 쓰지 않는다       | 자리를 정하는 쪽이 뷰냐 데이터냐로 갈린다                           |
| !   | 스크롤 `Content` 에 유니티 `LayoutGroup` 을 넣지 않는다                                           | `RecyclableScrollBase` 가 패딩, 간격, 정렬을 이미 들어 두 벌이 싸운다 |
| !   | 셀을 손으로 `Instantiate` 하지 않는다. `Initialize(dataSource, cellPrefab)` 뒤 갱신은 `Reload()` 다 | 에디터는 정상이고 런타임만 깨진다                                |
| !   | 셀 높이의 정본은 데이터소스다                                                                     | 프리팹이 들면 셀이 겹치거나 빈칸이 난다                            |
| !   | 선택 강조를 리스트 순회로 갱신하지 않고 `RefreshVisibleCells()` 를 부른다. 셀 이벤트는 `-=` 뒤 `+=` 다           | 셀이 재활용된다                                          |
| =   | 한 창에 목록이 둘이면 중첩 private 데이터소스를 둘 둔다                                                  | `IRecyclableScrollDataSource` 는 클래스당 한 번만 구현된다    |
| =   | 열 때 `ScrollToIndex(0)` 을 부른다                                                         | `Reload()` 는 스크롤 위치를 유지한다                         |

## 실패 신호

| 증상                     | 원인                                                                      | 어디                      |
| ---------------------- | ----------------------------------------------------------------------- | ----------------------- |
| 손으로 꽂은 셀이 전부 한 자리에 겹친다 | 데이터소스가 `null` 이라 항목이 0개다                                                | 셀 재활용                   |
| 목록이 통째로 비어 보인다         | `_cellPrefab` 미연결. `Initialize` 가 에러 로그만 남기고 리턴한다                       | 셀 재활용                   |
| 목록이 조용히 0행이다           | `PrefabAuto.Get` 경로에 에셋이 없어 `CreateForUI` 가 `null` 을 주고 호출부가 삼킨다        | 한 창에 목록이 둘이면 데이터소스도 둘이다 |
| 에디터는 정상인데 런타임만 깨진다     | `LateUpdate` 가 에디터에서는 `RefreshEditorPreview()`, 런타임에서는 `Reload()` 를 부른다 | 셀 재활용                   |
| 다시 연 팝업이 목록 중간부터 보인다   | `Reload()` 가 스크롤 위치를 유지한다                                               | 한 창에 목록이 둘이면 데이터소스도 둘이다 |
| `OnDespawn` 정리가 안 돈다   | 그리드 풀링은 `IPoolable` 을 부르지 않는다                                           | 셀 재활용                   |

## 설계

### 셀 재활용

`UIFramework/Scroll/`

둘 중 하나를 고른다. 겹쳐 쓰지 않는다.

| 무엇 | 언제 | 자리를 정하는 쪽 |
|---|---|---|
| `RecyclableGrid` (`RecyclableScrollBase` 상속, `ScrollRect` 파생) | 순서 있는 목록, 격자 | 뷰. 스크롤이 LayoutGroup 역할까지 한다 |
| `RecyclablePlane` | 정렬이 안 되는 자유 배치 화면 | 데이터. 뷰는 칸→픽셀 환산만 |

폴더에 있는 것은 이 둘과 공통 베이스 `RecyclableScrollBase` 뿐이다.

- 스크롤 Content 에 유니티 LayoutGroup 을 넣지 않는다. `RecyclableScrollBase` 가
  Padding, Spacing, ChildAlignment, Constraint 를 전부 갖고 있다. 두 벌이 되면 싸운다.
  격자 줄당 칸 수는 `Constraint`(`Flexible` / `FixedCount`)로 잡는다.
- 셀을 손으로 `Instantiate` 하지 않는다. 데이터소스를 물려야 그려진다.
  `Initialize(dataSource, cellPrefab)` → 이후 갱신은 `Reload()` 다 (`BagWindow`, `StageSelectPopup` 이 예시).
  빠뜨리면 에디터에선 정상으로 보이고 런타임에만 깨진다. `LateUpdate` 가 에디터에서는
  `RefreshEditorPreview()`(자식을 그냥 순회해 깔아 준다)를, 런타임에서는 `Reload()`(데이터소스
  기준)를 부르기 때문이다. 데이터소스가 null 이면 항목 0개라 손으로 꽂은 셀이 전부 `(0,0)` 에
  겹친다.
- `_cellPrefab` 미연결도 같은 증상이다. `Initialize` 는 프리팹이 없으면 에러 로그만 남기고
  그냥 리턴해서 목록이 통째로 비어 보인다. 프리팹에 물리거나 `Initialize(ds, prefab)` 로 넘긴다.
- 선택 강조를 카드 리스트 순회로 갱신하지 않는다. 셀이 재활용되므로
  `RefreshVisibleCells()` 를 부른다. 셀 이벤트 구독은 `-=` 후 `+=` 다.
  그리드 풀링은 `IPoolable` 을 부르지 않아 `OnDespawn` 정리가 돌지 않는다.

#### 한 창에 목록이 둘이면 데이터소스도 둘이다

`IRecyclableScrollDataSource` 는 클래스당 한 번만 구현된다. 창이 직접 구현하지 말고
목록마다 중첩 private 클래스를 하나씩 둔다. 창이 하나만 구현하면 두 번째 목록이 갈 곳이 없다.
아래는 모양만 보이는 예시다.

```csharp
public class TwoListPopup : BaseWindow
{
    [SerializeField] private RecyclableGrid _passiveScroll;
    [SerializeField] private RecyclableGrid _damageScroll;

    private PassiveSource _passiveSource = new PassiveSource();
    private DamageSource _damageSource = new DamageSource();

    private class PassiveSource : IRecyclableScrollDataSource { … }
    private class DamageSource  : IRecyclableScrollDataSource { … }
}
```

- `Initialize` 는 창 수명에 한 번, `Reload()` 가 그 뒤 전부다. 창은 캐시되므로 `_scrollReady`
  같은 플래그 하나로 가른다 (`StageSelectPopup`).
- `Reload()` 는 스크롤 위치를 유지 한다. `ClampContentPosition` 만 돌아서 지난번 끝까지
  내려간 자리가 그대로 남는다. 다시 연 팝업이 목록 중간부터 보인다. 열 때 `ScrollToIndex(0)` 을 부른다.
- 셀 프리팹은 `RecyclableGrid` 가 직접 `Instantiate` 한다. `PrefabAuto` 가 아니다.
  두 벌로 관리하지 말고 `_cellPrefab` 한 곳에만 둔다.
- `PrefabAuto` 로 없는 경로를 물면 목록이 조용히 빈다. `CreateForUI` 가 null 을 주고
  호출부의 `if (row == null) continue;` 가 그걸 삼킨다. 콘솔도 조용하다.
  실측: 존재한 적 없는 컴포넌트 경로를 물고 있어 데미지 목록이 0행이었다. `PrefabAuto.Get` 경로는 실제 에셋이 있는지 눈으로 확인한다.

