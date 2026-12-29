---
층: 방법
tags: [계통/데이터]
상태: 확정
갱신: 2026-09-15
---

# CD 데이터 수정 순서

상위: [[CD 데이터 파이프라인]]

수정 순서 엄수.

본 DB 는 Drive 스프레드시트다. 로컬 엑셀은 없다. 기획은 Drive 에서 시트를 고치고, 개발이 유니티에서 Ctrl+G 한 번으로 받아 굽는다.

```
Drive 루트 (Google Sheet Settings 의 URL)
  GameData/        <도메인>/XxxData   (파일 하나가 스프레드시트 하나, 탭 이름이 엑셀 시트 이름)
  Localization/    LocalizationData, DB/<표 이름>
      → Unity  Tools/GameData/Generate Code (Ctrl+G)
          1 Drive GameData 를 Library/GameData_Sheet 로 받는다
          2 데이터_내보내기.bat --in   → JSON (Assets/GameData/*.json)
          3 내부/코드생성.bat          → C# (Assets/Scripts/DataLoader/Generated/), _Enum.json
          4 GameEnum.cs 를 맞춘다
          5 Drive Localization 을 Library/Localization_Sheet 로 받아 번역_내보내기.bat (sync, export)
          6 sync 가 새 글자 행을 채운 시트만 Drive 로 되돌려 올린다
```

- 입력 사본은 `Library/GameData_Sheet`, `Library/Localization_Sheet` 이고 저장소 밖이다. Ctrl+G 때마다 Drive 에서 새로 받는다. 검사 스크립트(`이름과enum검사.py`, `컬럼이름검사.py`, `미사용정리.py`)와 bat 의 기본 입력도 이 사본이라, Ctrl+G 를 한 번 돌려 받아 둔 뒤에 쓴다.
- 행의 `FilePath` 가 파일 경로라서 Drive 의 폴더와 파일 이름을 바꾸지 않는다. 구글 시트 셀 안 줄바꿈이 `CRLF` 에서 `LF` 로 정규화된다.
- 설정은 `Tools/GameData/Google Sheet Settings`(Drive 루트 폴더 URL, Client ID, Secret 과 인증). Client Secret 은 그 PC 에디터 설정에만 둔다. 코드는 `Editor/DataLoader/SheetLoader/`.
- C# 코드젠 뒤에 Ctrl+G 가 성공으로 돌아와도 `Containers.Generated.cs` 열기 실패(Unity 가 파일을 잡고 있을 때)로 파일이 안 바뀐 일이 있었다. 끝나면 바뀐 컬럼이 `Generated/XxxData.cs` 에 실제로 들어갔는지 열어 확인한다.
- `데이터_내보내기.bat` 의 기본값은 「전부 다시 쓴다」다. 시트 전부를 매번 처리하고 JSON 을 무조건 덮어쓴다. 바뀐 것만 돌리려면 `--modified`(`-m`)를 쓴다.
- 로컬 엑셀로 되돌아가는 경로(엑셀 모드, 시트를 거꾸로 고치는 편대편집기와 밸런스 채우기 스크립트)는 없앴다. 시트에 값을 채우는 일은 Drive 에서 직접 한다.
