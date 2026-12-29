---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-28
---

# CD 엑셀 코덱

상위: [[CD 엑셀 시트]]

기본은 `translationKey`, UI 한 장만 예외다. `keyCodec` 기본을 `translationKey` 로 두고 `keyCodecs` 에는 `LocalizationData`(`flat`, 키 컬럼 `LocalKey`) 한 장만 적는다. 표를 늘려도 코덱은 손대지 않는다. 정본은 `translation.config.json` 이다. `targets` 에 `sheet` 를 적지 않는다. 적으면 그 이름의 파일을 찾으므로 다시 한 장으로 뭉친다.

작업 후 확인.

```bash
_DataExporter/Translation/bin/publish/translation.exe validate -c _DataExporter/Translation/translation.config.json --verbose
```

`errors=0` 이어야 한다. `translation.exe` 가 없으면 `.NET SDK 8` 로 처음 한 번 빌드된다(bat 이 알아서 한다).
