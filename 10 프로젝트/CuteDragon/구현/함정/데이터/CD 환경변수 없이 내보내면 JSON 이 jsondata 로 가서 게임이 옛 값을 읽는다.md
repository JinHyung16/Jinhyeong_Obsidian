---
층: 함정
tags: [계통/데이터, 계통/도구]
상태: 확정
갱신: 2026-09-29
---

# 환경변수 없이 내보내면 JSON 이 jsondata 로 가서 게임이 옛 값을 읽는다

## 요약

`node smart_exporter.js all` 을 환경변수 없이 돌리면 JSON 이 `_DataExporter/jsondata/` 에 써진다. 게임이 읽는 `Assets/GameData/` 는 그대로다.
내보내기 결과는 「DB n개, 성공 n」으로 멀쩡하게 나오고, 게임은 옛 JSON 을 읽는다.
`JSON_OUTPUT_PATH` 를 `Assets/GameData/` 로 주고 돌린다. `데이터_내보내기.bat` 은 이 값을 스스로 준다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 엑셀에서 행을 지우고 내보냈는데 부팅 때 그 행 값으로 표 적재가 실패한다 | JSON 이 `jsondata/` 로 갔다. `Assets/GameData/*.json` 의 수정 시각이 엑셀보다 이르다 |
| 코드 생성(Ctrl+G) 뒤 열거형은 새것인데 표는 옛것이다 | 열거형 JSON 은 유니티 코드 생성이 따로 굽고, 표 JSON 만 `jsondata/` 로 갔다 |
| `미사용정리.py` 가 지울 JSON 을 못 찾는다 | 정리는 `Assets/GameData/` 를 보는데 새 JSON 이 거기 없다 |

## 설계

| 자리 | 값 |
|---|---|
| 출력 폴더 기본값 | `smart_exporter.js` 의 `jsonOutputPath`, 없으면 `process.cwd()/jsondata` |
| bat 이 주는 값 | `데이터_내보내기.bat` 의 `set "JSON_OUTPUT_PATH=%SCRIPT_DIR%..\Assets\GameData\"` |
| Bash 에서 돌릴 때 | `JSON_OUTPUT_PATH="C:/Project/BattleCruiser/Assets/GameData/" node smart_exporter.js all` |
| `jsondata/` | `_DataExporter/.gitignore` 에 들어 있어 git 에도 안 보인다 |

## 실측

2026-09-29 한 회차 동안 내보내기를 여러 번 돌렸는데 `Assets/GameData/TutorialStepData.json` 은 01:44 그대로였다. 엑셀은 01:53 에 고쳤다. 부팅 콘솔에 `'TutorialStepData' 로드 실패: "EnsureSkillGuideGold" 를 TutorialEnterActionType 으로 못 바꿈` 이 떴고, 환경변수를 주고 다시 뽑자 사라졌다.

관련: [[CD 데이터 파이프라인]]
