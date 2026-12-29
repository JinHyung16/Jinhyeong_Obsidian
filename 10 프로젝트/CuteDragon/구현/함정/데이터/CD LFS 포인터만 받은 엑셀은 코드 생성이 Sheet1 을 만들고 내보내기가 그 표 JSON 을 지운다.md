---
층: 함정
tags: [계통/데이터, 계통/도구]
상태: 확정
갱신: 2026-10-13
---

# LFS 포인터만 받은 엑셀은 코드 생성이 Sheet1 을 만들고 내보내기가 그 표 JSON 을 지운다

## 요약

엑셀은 Git LFS 로 받는다. 체크아웃에서 LFS 본체를 못 받은 파일은 130 바이트짜리 포인터 글자 파일로 남는다.
그 상태로 `데이터_내보내기.bat` 을 돌리면 그 표의 JSON 이 「미사용」으로 지워지고, 코드 생성(Ctrl+G)은 그 표의 생성 클래스를 지운 뒤 엉뚱한 `Sheet1` 컨테이너를 만든다.
두 도구 모두 성공으로 끝나고, 컴파일이 `Sheet1`, 지워진 컨테이너 이름으로 깨진다. `git lfs pull --include=<경로>` 로 본체를 받고 다시 돌린다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 코드 생성 뒤 `Containers.Generated.cs` 에 `Sheet1DictionaryContainer` 가 생기고 `'Sheet1' 형식을 찾을 수 없다` 가 뜬다 | 포인터 파일을 엑셀로 읽다 시트 이름을 못 얻었다 |
| 내보내기 끝에 쓰는 표의 JSON 이 「미사용, 삭제」로 찍힌다 | 그 표를 낳는 엑셀이 포인터라 시트가 없다 |
| `git lfs ls-files` 에서 그 파일만 `-` 이고 수정한 적이 없다 | 본체를 못 받았다. 수정한 파일도 `-` 로 보이니 크기(130 바이트)로 가린다 |

## 실측

2026-10-13 `Weapon/Method/Skill/Module/AscensionDragon.xlsx`(시트 `WeaponMethodSerpentData`)가 포인터였다. 내보내기가 `WeaponMethodSerpentData.json` 을 지우고 코드 생성이 `Sheet1` 을 만들어 컴파일 오류 4건이 났다. `git lfs pull` 로 5319 바이트 본체를 받은 뒤 다시 돌리자 둘 다 원래대로 돌아왔다. 지워진 JSON 은 `git restore` 로 되살렸다.

관련: [[CD 데이터 파이프라인]], [[CD 환경변수 없이 내보내면 JSON 이 jsondata 로 가서 게임이 옛 값을 읽는다]]
