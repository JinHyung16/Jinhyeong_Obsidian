---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# DataContainer 베이스

상위: [DataFramework - 컨테이너](DataFramework%20-%20컨테이너.md)

## 요약

- `DataContainer` 가 로드 골격이다.
- Main 은 기본 키 자료구조, Sub 는 그 외 컬럼 인덱스 훅이다.
- Sub 컬렉션은 매 로드마다 Main 뒤에 새로 만든다. 재로드 시 중복이 안 쌓인다.

## 설계

```csharp
public abstract class DataContainer<TKey, TValue> : DataContainer
    where TValue : class, IDataKey<TKey>, IData
{
    protected abstract void MainCollectionConstructor(int count);
    protected abstract void MainCollectionAdd(TKey key, TValue value);

    /// 매 로드마다 Main 뒤에 새로 만든다 — 재로드 시 중복 누적 없음
    protected abstract void SubCollectionConstructor(int count);
    /// 행마다 MainCollectionAdd 뒤에 불린다
    protected abstract void SubCollectionAdd(TKey key, TValue value);

    protected abstract void OnLoadCompleted();

    public override void LoadJson(string text)
    {
        List<TValue> list = Deserialize(text);
        MainCollectionConstructor(list?.Count ?? 0);
        SubCollectionConstructor(list?.Count ?? 0);
        for (int i = 0; list != null && i < list.Count; i++)
        {
            TValue item = list[i];
            if (item == null) { continue; }
            MainCollectionAdd(item.Key, item);
            SubCollectionAdd(item.Key, item);
        }
        SetLoaded(true);
        OnLoadCompleted();
    }
}
```
