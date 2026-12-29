---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD 엑셀 번역 시트

상위: [[CD 엑셀 시트]]

어휘 셋이 다르다(`LocalKey`, `TranslationKey`, `TranslationData`). `GameData/` 밖이다. `smart_exporter` 도 `Ctrl+G` 도 타지 않는다. 굽는 것은 `_DataExporter/Translation/` 의 `translation.exe` 고, 출력은 `Assets/GameData/Localization/{Korean,English,LocalizationManifest}.json` 이다. 돌리는 것은 `번역_내보내기.bat` 이다(sync 뒤 export). `데이터_내보내기.bat` 과는 서로 부르지 않는다. sync 가 디스크의 `Assets/GameData/*.json` 을 읽으므로 게임 DB 엑셀을 고쳤으면 그 bat 을 먼저 돌린다.

```
Drive 루트/Localization/   (받은 사본은 Library/Localization_Sheet)
    LocalizationData              LocalKey        UI, 코드에서 박아 쓴다 (한 장, 손으로 쓴다)
    DB/<표이름>                    TranslationKey  게임 DB 컬럼의 번역 (표마다 한 장, 생성물)
       ElpisData.xlsx  SkillData.xlsx  …
```

DB 쪽은 표마다 파일이 갈린다. 파일명 = 시트명 = 표 이름이고, `naming.translationSheetPrefix` 가 비어 있어 `targets` 에 `sheet` 를 안 적으면 SDK, 생성기 양쪽 다 표 이름으로 푼다.

어휘 셋을 섞지 않는다.

| 어휘 | 뜻 | 어디 |
|---|---|---|
| `LocalKey` | UI, 코드에서 박아 쓰는 키. `Game.LocalKey` enum 멤버와 글자 그대로 1:1 | `LocalizationData.xlsx` 의 키 컬럼 |
| `TranslationKey` | 게임 DB 의 `시트명_컬럼명`. 예 `ElpisData_Name`. 행 식별자는 안 들어간다 | `DB/<표이름>.xlsx` 의 키 컬럼 |
| `TranslationData` | DB 컬럼 번역 데이터 자체 | `DB/` 아래 표마다 한 장 |
