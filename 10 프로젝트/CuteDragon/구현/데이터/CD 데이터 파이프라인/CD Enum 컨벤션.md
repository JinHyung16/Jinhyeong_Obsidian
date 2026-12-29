---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD Enum 컨벤션

상위: [[CD 데이터 파이프라인]]

- `E` 접두사 금지, 무조건 `~Type` 접미사. (예: `StatType`, `CurrencyType`, `WindowType`)
- 파이프라인이 자동 정규화하고 위반 시 경고를 낸다. 경고가 보이면 엑셀 원본을 고친다.
- `GameEnum.` 을 앞에 붙이지 않는다. `GameEnum.cs` 는 `namespace Game` 에 `public enum` 을 나열할 뿐이고 감싸는 클래스가 없다. 프로젝트 네임스페이스가 전부 `Game.*` 라 그냥 `StatType` 으로 쓴다.

## enum 정의 파일

- 정의 파일은 `_DataExporter/GameData/_Enum/` 폴더 안에서 enum 이름의 첫 글자로 갈린다(`_EnumA.xlsx` … `_EnumW.xlsx`). 파일 안의 시트명은 전부 `Enum` 이고 열 하나가 enum 하나다(1행 = enum 이름, 2행부터 = 멤버, 자료형 행이 없다). 파일이 몇 개든 출력은 `Assets/GameData/_Enum/_Enum.json` 하나이고 `GameEnumGenerator.JsonFolder` 가 그 폴더다. `GameEnumAutoGenerator` 는 `EndsWith("_Enum.json")` 로 본다.
- 이 폴더는 정리용이 아니라 예외다. `processExcelFile` 이 병합 분기보다 먼저 `processEnumFile` 로 빠지므로 `FilePath`/`FolderPath` 가 붙지 않고 「한 표의 조각」 경로를 안 탄다.
- 새 enum 은 그 첫 글자 파일의 맨 오른쪽 열에 붙인다. 해당 글자 파일이 없으면 같은 폴더의 아무 `_Enum*.xlsx` 를 복사해 열을 지우고 `_Enum<글자>.xlsx` 로 이름을 바꾼다.
- 멤버 순서가 곧 enum 값이다. 열을 옮길 때는 열째로 옮기고 셀 순서를 건드리지 않는다. 중간에 멤버를 끼워 넣으면 뒤 멤버의 값이 전부 밀려 JSON 에 숫자로 박힌 것이 어긋난다.
- 같은 enum 이 여러 열, 여러 파일에 걸치면 내보내기가 경고한다(`enum 'X' 이 N곳에 나뉘어 있다`). 한 곳으로 합친다.
- `--modified` 로 돌려도 안전하다. `flushEnumJson` 이 어느 모드든 `_Enum*` 전수를 다시 읽어 쓴다. 처리된 파일만 쓰면 나머지 파일 enum 이 통째로 사라진다.
- 기획이 `데이터_내보내기.bat` 을 돌리면 `_Enum.json` 이 갱신되고, 임포트를 본 `GameEnumAutoGenerator`(AssetPostprocessor)가 `GameEnumGenerator` 를 돌려 `GameEnum.cs` 를 만든다. 개발이 `Ctrl+G` 를 누르면 code 모드가 `_Enum.json` 만은 같이 갱신하고(런타임 소비처가 없는 enum 코드젠 입력이라 예외다) `DataGenRunner` 가 `GameEnumGenerator` 를 직접 부른다. 임포트 후처리에만 맡기면 JSON 내용이 같을 때 안 돌아 `GameEnum.cs` 가 뒤처진다. 내용이 같으면 파일을 쓰지 않아 임포트 루프가 없다.

## 판별 어휘는 코드 상수가 아니라 enum 이다

`switch` 로 갈리는 값, 「이 행이 어떤 종류냐」를 정하는 값은 enum 정의 파일에 넣고 컬럼 자료형을 그 enum 이름으로 적는다. 코드에 `const string PatternRing = "ring";` 같은 걸 두지 않는다.

```
_Enum/_EnumE.xlsx  ElementType = Water, Fire, Grass, ...   첫 글자로 파일이 갈린다
테이블 자료형 행    ElementType : ElementType!          string! 이 아니다
JSON              "ElementType": "Water"              enum 멤버와 글자 그대로 같아야 한다
C#                public ElementType ElementType
```

자료형이 enum 이면 값도 enum 멤버 표기를 그대로 쓴다. Newtonsoft 는 대소문자를 무시해 파싱하므로 `"water"` 도 런타임에는 돌아간다. 그래서 어긋난 것이 어떤 검사에도 안 걸리고 쌓인다. 표를 읽는 사람이 enum 정의와 대조할 수 없으면 그 컬럼이 enum 인지도 알 수 없다. 엑셀 값은 enum 정의 파일의 멤버를 복사해 넣는다.

- 표의 신원 컬럼 자체가 enum 이 되는 게 정상이다. 그 표가 곧 어휘일 때가 그렇다(`EnemyData.EnemyType`, `ElementData.ElementType`, `CurrencyData.CurrencyType`). 이때 콘크리트 컨테이너의 인덱스도 `Dictionary<그 enum, T>` 가 된다.
- 어휘를 소비하는 컬럼만 enum 인 경우도 있다(`ElpisData.UltimateType : ElpisUltimateType`).
- 런타임 모델, 세이브 필드도 같이 enum 으로 바꾼다. Newtonsoft 는 세이브의 옛 문자열도 이름으로 읽는다.
- 「switch 라벨이라 const 여야 한다」는 enum 을 안 쓴 이유가 못 된다. enum 이면 switch 가 그대로 된다.

## 예약 이름 충돌

`UnityEngine`, `System` 과 겹치는 enum 이름을 쓰지 않는다. enum 은 `namespace Game` 바로 아래에 생겨서 `Game.*` 전 파일에서 같은 이름의 UnityEngine 것을 가린다.

- 런타임이 먼저 깨져 있으면 에디터 어셈블리는 컴파일조차 안 돼서 이 에러가 가려진다. 런타임을 고친 뒤에 다시 잰다. `CuteDragon.sln` 은 에디터 프로젝트를 포함하므로 그때 잡힌다.
- 게이트가 전수로 막는다. `내부/게이트/이름과enum검사.py` 의 「예약 이름 충돌」이 `unity_type_names.txt`(Unity, System, TMPro 직속 타입 목록)와 대조하고, 걸리면 종료 코드 1 을 내 `데이터_내보내기.bat` 이 `[STOP]` 을 띄운다.
- `unity_type_names.txt` 는 유니티 버전업, 패키지 변경 때 낡는다. `게이트/unity타입목록` 에서 재생성한다(`Library/ScriptAssemblies` 가 비어 있으면 `UnityEngine.UI`, `TMPro` 가 빠진다).

## 어휘를 소비하는 C# 필드는 이름을 enum 멤버와 글자 그대로 맞춘다

`StatSnapshot` 이 그 자리다. 필드 이름이 `StatFieldType` 멤버와 1:1 로 같다. 그래서 `StatSnapshotValue.cs` 의 `Value(StatFieldType)` switch 는 `case StatFieldType.X: return X;` 밖에 없는 파생물이고, 사람이 매핑을 적을 자리가 없다.

- 이름이 어긋나면 아무 에러도 안 난다. 대조표(switch)가 있으면 새 스탯을 넣을 때 한 줄을 빠뜨리고 `Value()` 가 조용히 `0.0` 을 돌려준다.
- 검사는 `Tools/GameData/Validate Stat Fields` 다. enum 멤버마다 값을 꽂아 `Value()` 로 되읽어 ① 같은 이름 필드가 없는 멤버 ② enum 에 없는 필드 ③ `Value()` 가 그 필드를 안 돌려주는 멤버를 잰다. 전부 0 이 통과다. 파생 항(`GunFireInterval`, `FireRate`)만 예외 목록에 있다.
- `StatSnapshot` 을 `double[]` 로 접지 않았다. bool 스탯이 `s[X] != 0` 이 되어 판정 코드가 나빠지고, 얻는 것은 「새 스탯에 필드 선언 한 줄 안 씀」뿐이다. 새 스탯이 생기면 `StatManager` 계산식과 전투 소비처를 어차피 쓴다. [[스탯 스냅샷 필드]]
- 대량 개명은 정규식으로 밀지 않는다. 서로 다른 클래스가 같은 옛 이름을 갖고 있을 수 있고, 그중 하나는 새 이름을 이미 다른 뜻으로 갖고 있어 수신자를 추측하면 조용히 다른 필드를 읽는다. 선언만 먼저 개명하고 컴파일 오류가 지목한 (행, 열) 만 고친다.
