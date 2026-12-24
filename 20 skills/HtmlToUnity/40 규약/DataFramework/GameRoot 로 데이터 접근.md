---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# GameRoot 로 데이터 접근

상위: [DataFramework](DataFramework.md)

## 요약

- 접근은 `GameRoot` 하나로 한다.
- 기본 창구는 GameRoot 프로퍼티다.
- 이유: 게임별 접근이 `GameRoot.<게임>.cs` 한 곳에 도메인 묶음으로 모인다.

## 규칙

- `DataManager.Instance.GetContainer<T>()` 직접 호출은 그 목록을 우회한다.

## 설계

```csharp
var mode  = GameRoot.Instance.ModeDataContainer.Get(StageLevelType.Normal);          // enum 키 단건
var parts = GameRoot.Instance.UnitPartDataContainer.GetGroup("unit_code");           // Code 묶음
var theme = GameRoot.Instance.StageThemeDataContainer.Get(0);                        // int Id
var all   = GameRoot.Instance.CurrencyDataContainer.AllValues;
```

```csharp
// GameRoot.cs (공용 partial) — 게임별 프로퍼티는 GameRoot.<게임>.cs 에 도메인 묶음으로 쓴다
public sealed partial class GameRoot
{
    public static GameRoot Instance => _instance ??= new GameRoot();

    public ModeDataContainer ModeDataContainer => GetContainer<ModeDataContainer>();
    public ModeBgDataContainer ModeBgDataContainer => GetContainer<ModeBgDataContainer>();

    private static GameRoot _instance;
    private GameRoot() { }
    private T GetContainer<T>() where T : class, IDataContainer => DataManager.Instance.GetContainer<T>();
}
```
