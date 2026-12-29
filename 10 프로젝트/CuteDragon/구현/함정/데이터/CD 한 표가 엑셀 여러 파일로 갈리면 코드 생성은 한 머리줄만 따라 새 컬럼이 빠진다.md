---
층: 함정
tags: [계통/데이터, 계통/도구]
상태: 확정
갱신: 2026-10-27
---

# 한 표가 엑셀 여러 파일로 갈리면 코드 생성은 한 머리줄만 따라 새 컬럼이 빠진다

## 요약

내보내기는 행마다 칸을 쓰므로 한 파일에만 넣은 새 컬럼도 JSON 에 들어간다. 코드 생성(`Generate Code`)은 한 파일의 머리줄로 클래스를 만들어서, 다른 파일 머리줄에 없는 컬럼은 `Generated/` 클래스에 안 생긴다.
컴파일도 되고 경고도 없다. 그 컬럼을 읽는 코드만 기본값으로 돈다.
같은 시트 이름을 가진 엑셀은 머리줄을 같게 맞춘다. gen 뒤 새 컬럼이 `Generated/` 에 있는지 grep 한다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| JSON 에는 새 컬럼이 있는데 `Generated/XxxData.cs` 에 필드가 없다 | 그 표의 다른 조각 파일 머리줄에 컬럼이 없다 |
| 방식 표의 각, 수를 바꿨는데 스킬에서 안 바뀐다 | 스킬 값(`SkillValueData` 의 `Arc`, `Count`)이 방식 표 값을 덮는다. 둘 다 본다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 새 컬럼 | 그 시트 이름을 가진 엑셀을 전부 찾아(openpyxl `sheetnames`) 머리줄에 같이 넣는다. 머리줄 차이는 기획이 고친다 |
| gen 뒤 | 새 컬럼 이름을 `Assets/Scripts/DataLoader/Generated/` 에서 grep |

## 실측

2026-10-27 `WeaponMethodSpreadData`(`Weapon/Method/Spread.xlsx`, `Skill/CuttingWind.xlsx`, `Skill/TailSpin.xlsx`)에서 `TailSpin` 에만 `StraightDistance`, `TurnSeconds` 를 넣었더니 JSON 에는 들어가고 Generated 클래스에는 안 생겼다. 세 파일 머리줄을 같게 맞추자 생성됐다.

관련: [[CD 데이터 파이프라인]], [[CD 엑셀 시트]]
