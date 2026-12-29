---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD LocalizationData 엑셀

상위: [[CD 엑셀 시트]]

손으로 쓰는 한 장은 루트에, 생성물은 `DB/` 에 둔다. 엑셀 폴더 모드가 하위까지 재귀로 찾으므로 깊이는 상관없다. 같은 이름의 시트를 두 곳에 두지만 않으면 된다.

| 행 | 내용 |
|---|---|
| 1 | 헤더, `LocalKey`, `Korean`, `English` (`Id` 는 두지 않는다. [[CD 엑셀 시트 컨벤션]]) |
| 2 | 자료형 행 (`naming.dataRowOffset: 1` 이 건너뛴다) |
| 3~ | 데이터 |

- `LocalKey` 는 `Game.LocalKey` enum 멤버와 글자 그대로 같다. 이 시트에 행을 넣고 `번역_내보내기.bat` 을 돌리면 멤버가 생긴다. enum 을 굽는 규칙과 쓰는 법은 [[CD 데이터 파이프라인]] 「CLAUDE.md 에서 옮긴 규칙과 근거」 가 든다. 키는 영문, 숫자, `_` 만 되고 숫자로 시작할 수 없다. `None` 은 쓸 수 없다. 안 맞는 키는 enum 에서 빠지고 export 경고에 남는다(`LocalizationDataContainer.Validate` 가 「LocalKey 에 없다」로 다시 잡는다).
- 색, 굵기, 크기 태그(`<color=#c886ff>`, `<b>`, `<size=127%>`, `<mark=#ffd75f26>`)는 기획이 시트 값에 직접 넣는다. 규칙과 예외는 [[CD 데이터 파이프라인]] 「CLAUDE.md 에서 옮긴 규칙과 근거」 가 든다.
- 서식 문자는 `{0}` 이다. `string.Format` 이므로 `.ToString("0.0")` 류는 `{0:0.0}` 으로 값 안에 넣는다. 원문과 번역의 플레이스홀더 집합이 다르면 런타임 `FormatException` 이다. `validate` 가 오류로 잡는다.
- 접미, 접두로 붙는 조각은 선행/후행 공백을 값에 넣는다(`· 경계 {0}` 의 앞 공백). 키만 `Trim` 되고 값은 그대로 실린다.
- `const string` 에는 조회를 못 넣는다(CS0133), 기본 매개변수도 안 된다(CS1736). `static string X => …` 프로퍼티나 `= null` + `?? Localization.GetString(...)` 로 푼다.
