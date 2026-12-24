---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# Dictionary 컨테이너 베이스

상위: [DataFramework - 컨테이너](DataFramework%20-%20컨테이너.md)

## 요약

- 키가 유일하면 `DictionaryContainer`, 같은 키에 여러 행이면 `DictionaryGroupContainer` 다.
- 이 저장소에는 `DictionaryContainer` 만 있다.
- 나머지 베이스는 처음 필요한 게임이 만들고 공용으로 올리는 것이 기본이다 (GameFramework 「공용으로 올리는 기준」).

## 규칙

- `All` 과 `AllValues` 는 서로 없는 쪽이 있으니 베끼기 전에 베이스 파일을 연다.
- 중복 키는 `MainCollectionAdd` 에서 에러를 찍고 버리는 것이 기본이다. 이유: 덮어쓰면 뒤 행이 앞 행을 조용히 지운다.
- `Clear()` 는 베이스가 `SubCollectionConstructor(0)` 까지 불러 주므로 컨테이너마다 재정의할 필요가 없다.

## 설계

| 베이스 | 담는 모양 | 언제 | 주는 것 |
|---|---|---|---|
| `DictionaryContainer<TKey,TValue>` | `<Key, Value>` | 키가 유일 | `Get` / `TryGet` / `ContainsKey` / `AllValues`(캐시) / `Count` |
| `DictionaryGroupContainer<TKey,TValue>` | `<Key, List<Value>>` | 같은 키에 여러 행 | `Get`(리스트) / `All` / `Count` |
