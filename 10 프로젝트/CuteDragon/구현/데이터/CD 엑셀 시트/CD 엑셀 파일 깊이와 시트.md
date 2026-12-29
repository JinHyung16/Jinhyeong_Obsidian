---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD 엑셀 파일 깊이와 시트

상위: [[CD 엑셀 시트]]

파일 하나에 시트 하나, 깊이가 뜻을 정한다.

시트명 = 테이블명이고 도메인 폴더 아래 둔다. `GameData` 루트에 낱개 `.xlsx` 를 두지 않는다. 깊이 1 은 파일명도 시트명과 같고, 깊이 2 이상(조각)은 파일명이 그 행의 이름이다.

```
GameData/Elpis/ElpisData.xlsx            시트 이름도 ElpisData 하나뿐
GameData/Elpis/ElpisAttackData.xlsx
GameData/Stage/StageConfigData.xlsx
```

| 깊이 | 뜻 | 번호 접두 `01_` 의 뜻 | 보기 |
|---|---|---|---|
| 1 | 도메인 묶음. 파일 하나가 표 하나 | 폴더 진열 순서 (출력에 안 나온다) | `Elpis/ElpisData.xlsx` |
| 2 이상 | 한 표의 조각. 파일 하나가 행 하나 | 표의 행 순서 | `Weapon/Method/Skill/FrostBreath.xlsx` (시트는 `WeaponMethodLobData`) |

조각의 이름은 파일명이 든다. 이름을 폴더로 만들고 그 안에 시트명과 같은 파일 하나를 넣지 않는다. 익스포터는 시트명으로 합치므로 파일명은 자유다. 폴더는 조각을 여럿 묶을 때만 만든다(`Weapon/Method/Skill/Module/`).

번호는 경로값에서 떨어져 나간다(`FolderPath` = `Elpis`, `Weapon/Method/Skill`). 깊이 1 표에도 `FilePath`/`FolderPath` 가 붙지만 그건 신원이 아니다(한 파일에 여러 행이라 모든 행에 같은 값이 박힌다). 신원으로 쓰는 것은 깊이 2 이상, 「한 파일 = 한 행」일 때뿐이고 그 신원은 `FilePath` 다(`Weapon/Method/Skill/FrostBreath`). `FolderPath` 를 신원으로 읽는 것은 폴더 자체를 설명하는 행뿐이다.

예외는 `_Enum/` 하나다([[CD Enum 컨벤션]]). 그 폴더의 파일은 조각 취급을 안 받는다.

한 파일에 시트를 여럿 두면 누가 무엇을 잡고 있는지 안 보이고, 한 시트만 고치려 해도 파일 전체가 잠긴다.
