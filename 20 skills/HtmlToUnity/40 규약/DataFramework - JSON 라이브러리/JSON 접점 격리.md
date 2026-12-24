---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# JSON 접점 격리

상위: [DataFramework - JSON 라이브러리](DataFramework%20-%20JSON%20라이브러리.md)

## 요약

- 접점을 한 곳으로 격리한다.
- 기본으로 라이브러리 이름이 `JsonSettings.cs`(설정)와 `DataContainer.Deserialize`(호출) 두 곳에만 나온다.
- 세 파일 이상이면 격리가 깨진 신호다.
- 이유: 격리돼 있으면 라이브러리 교체가 파일 1개 수정이다. 안 돼 있으면 컨테이너 수십 개의 `using` 과 전 파일의 `[JsonProperty]` 를 걷어내야 한다.

## 규칙

- 행 클래스 속성도 접점이다. 생성기가 `[JsonProperty("Id")]` 를 찍으면 속성 이름을 생성기 설정 한 곳에서 바꿀 수 있게 두는 것이 기본이다.
- 컬럼명과 프로퍼티명이 같으면 대개 속성이 필요 없다.

## 설계

```csharp
// JsonSettings.cs — 설정
namespace JinHyung.Data
{
    public static class JsonSettings
    {
        public static readonly JsonSerializerSettings Default = new JsonSerializerSettings { /* … */ };
    }
}
```

```csharp
// DataContainer.cs — 라이브러리 호출은 이 한 곳뿐이다
protected List<TValue> Deserialize(string text)
    => string.IsNullOrEmpty(text)
        ? null
        : JsonConvert.DeserializeObject<List<TValue>>(text, JsonSettings.Default);
```
