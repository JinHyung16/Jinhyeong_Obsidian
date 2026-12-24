---
분류: 규약
성격: 방향
tags:
  - htmltounity
---

# 컨테이너 Validate

상위: [DataFramework - 컨테이너](DataFramework%20-%20컨테이너.md)

## 요약

- 검증 함수를 컨테이너에 같이 넣는다.
- 이관은 「원본과 같은 수의 같은 값이 들어왔다」다.
- `Validate` 는 로드 직후 `DataManager` 가 전부 부른다.

## 규칙

- #강제 [원칙 R7](HtmlToUnity%20원칙.md#R7) 행 수 어설션은 게이트 G1 의 통과 증명이다 ([단계별 통과 조건](단계별%20통과%20조건.md)). 원본 수를 상수로 박아 둔다.
- 기본으로 행마다 한 줄씩 `StringBuilder` 에 모아 한 번 넘긴다. 이유: `ValidateAll` 은 컨테이너당 로그 한 줄이라 첫 불량 행에서 `return false` 하면 30행 오류에 30번 돌린다.
- 메시지에 `{Name}` 은 필요 없다. 이유: `ValidateAll` 이 `'<테이블>' 검증 실패:` 를 앞에 찍는다.
- `base.Validate` 를 먼저 체인한다 (행 0개 검사). 실패해도 멈추지 않고 계속 모은다.
- 반환은 `errorMessage.Length == 0` 이다. 성공 시 빈 문자열이지만 `ValidateAll` 은 실패할 때만 읽는다.
- 원본 수의 출처를 프로젝트 문서에 남기는 것이 기본이다. 이유: 원본이 바뀌었을 때 어디서 다시 셀지 보인다.

## 설계

```csharp
public class CharacterDataContainer : CharacterDataDictionaryContainer
{
    private const int OriginRowCount = 8;

    public override bool Validate(out string errorMessage)
    {
        var sb = new StringBuilder();

        if (base.Validate(out string baseError) == false)
        {
            sb.AppendLine(baseError);
        }

        if (Count != OriginRowCount)
        {
            sb.AppendLine($"행 수 {Count} — 원본 {OriginRowCount}");
        }

        foreach (var v in AllValues)
        {
            if (string.IsNullOrEmpty(v.Code))
            {
                sb.AppendLine($"Id {v.Id} 의 Code 가 비었다");
            }
        }

        errorMessage = sb.ToString();
        return errorMessage.Length == 0;
    }

    /// 다른 테이블 참조 컬럼 — 전 테이블 로드 뒤에 불린다
    public override void AfterAllTableLoaded()
    {
        foreach (var v in AllValues)
        {
            if (GameRoot.Instance.CharacterGradeDataContainer.Get(v.GradeCode) == null)
            {
                Log.Error($"{Name}: Id {v.Id} 의 GradeCode '{v.GradeCode}' 가 없다");
            }
        }
    }
}
```
