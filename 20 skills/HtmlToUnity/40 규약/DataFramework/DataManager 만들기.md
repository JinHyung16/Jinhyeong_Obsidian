---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# DataManager 만들기

상위: [DataFramework](DataFramework.md)

## 요약

- `DataManager` 가 발견, 로드, 검증을 한다.
- 라벨 하나로 게임 폴더 `Data/` 의 JSON 을 전부 읽는다.
- 기본은 리플렉션 스캔 대신 사람이 쓴 등록 목록이다.

## 규칙

- 등록 목록을 사람이 들고 있어야 무엇이 로드되는지 파일 하나로 보인다. 스캔은 안 쓰는 컨테이너까지 만들고 로드 순서를 숨긴다.
- JSON 매칭 키는 `IDataContainer.Name` 이다. JSON 파일명에서 확장자를 뺀 것이다.
- `InitializeFromJson` 을 같이 만드는 것이 기본이다. 이유: 재생해야만 도는 데이터는 정답지 채점·헤드리스 검증에 못 쓴다 (Client 「ⓕ 하네스는 사용자 세이브를 건드릴 수 없어야 한다」).

## 설계

```csharp
public class DataManager
{
    public const string GameDataLabel = "game_data";   // 게임 폴더 Data/ JSON 의 어드레서블 라벨

    public async Task InitializeAsync(CancellationToken ct = default)
    {
        RegisterContainers();                                   // ContainerRegister 의 손으로 쓴 목록
        var jsonByName = await LoadJsonTextByNameAsync(ct);      // 라벨 하나로 전 JSON 로드
        foreach (var kv in _containers) { LoadOne(kv.Key, kv.Value, jsonByName); await Task.Yield(); }
        ValidateAll();              // Validate 전부
        AfterAllLoaded();           // AfterAllTableLoaded 전부
        _initialized = true;
    }

    /// 에디터 검증 하네스 전용 — 어드레서블·Play 없이 JSON 텍스트를 직접 넣는다
    public void InitializeFromJson(IReadOnlyDictionary<string, string> jsonByName) { … }

    public void Register<T>(T container) where T : DataContainer { _containers[typeof(T)] = container; }

    public T GetContainer<T>() where T : class, IDataContainer { … }
}
```
