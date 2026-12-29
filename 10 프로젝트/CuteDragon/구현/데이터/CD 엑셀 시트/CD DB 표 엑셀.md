---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD DB 표 엑셀

상위: [[CD 엑셀 시트]]

손으로 만들지 않는다.

| 컬럼 | 내용 |
|---|---|
| `TranslationKey` | `<시트명>_<컬럼명>`. 예 `ElpisData_Name`. `sync` 가 적는다 |
| `Id` | 그 표의 행 식별자. `sync` 가 적는다 |
| `Korean` | 게임 DB 원문. `sync` 가 채운다. 손으로 고치지 않는다 (고칠 곳은 게임 엑셀이다) |
| `English` | 번역가가 채운다 |
| `_State` | `sync` 가 적는다. `신규` / `원문변경` / `삭제됨` / 빈칸 |

이 시트는 생성물이다. 어느 표의 어느 컬럼을 번역하는지는 `_DataExporter/Translation/translation.config.json` 의 `targets` 가 정본이고, 행은 `translation.exe sync` 가 게임 JSON(`gameData` 섹션이 가리키는 `Assets/GameData`)에서 끌어와 채운다. 손으로 돌릴 일이 있으면 이것이다.

```bash
_DataExporter/Translation/bin/publish/translation.exe sync -c _DataExporter/Translation/translation.config.json --dry-run
```

| 플래그 | 뜻 |
|---|---|
| `--dry-run` | 결과만 보여 주고 시트에 쓰지 않는다 |
| `--prune` | 게임 DB 에서 사라진 키의 행을 지운다. 기본은 안 지우고 `_State` 에 `삭제됨` 표시만 |

- 기존 번역은 지우지 않는다. 원문이 바뀌면 `_State` 에 `원문변경`, 번역문 앞에 `[번역수정필요]` 를 붙인다. 같은 원문의 번역이 다른 표에 있으면 끌어다 넣고 `[추천데이터로 번역됨]` 을 붙인다. 두 표식은 번역가가 확인 뒤 지운다. 남아 있으면 `validate` 가 잡는다.
- DB 에서 사라진 행은 `_State` 에 `삭제됨` 으로 남는다(`--prune` 을 줘야 지운다).
- 바뀐 것이 없는 시트는 파일을 아예 쓰지 않는다.
- `LocalizationData`(UI 한 장)는 `sync` 가 건너뛴다. 손으로 쓰는 시트라 `sourceTable` 이 없다. 경고 1건이 정상이다.
- 번역 대상을 늘리려면 `targets` 에 줄을 추가하고(`sheet` 는 적지 않는다) `Ctrl+G` 를 돈다. 코드 생성기가 그 표의 데이터 클래스에 `ApplyLocalize` 를 낸다. 시트만 채워도 화면에는 안 닿는다.
- `gameData` 섹션이 `sync` 의 원문 출처다. `{ "type": "json", "path": "../../Assets/GameData" }`. 없으면 `sync` 가 「gameData 섹션이 없습니다」로 선다.
- 원문 언어(`Korean`)는 게임 엑셀이 진실 소스다. 번역 시트의 `Korean` 은 사본이라 다음 최신화에서 덮인다.
