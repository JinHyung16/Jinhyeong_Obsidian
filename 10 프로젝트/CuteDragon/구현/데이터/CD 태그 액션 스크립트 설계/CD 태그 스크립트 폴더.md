---
층: 방법
tags: [계통/액션스크립트]
상태: 확정
갱신: 2026-10-02
---

# CD 태그 스크립트 폴더

상위: [[CD 태그 액션 스크립트 설계]]

`_DataExporter/ActionScript/`

기획이 찾는 경로는 `_DataExporter/ActionScript/Design/...` 다.

```
_DataExporter/ActionScript/
  Design/          기획이 쓰는 .js 원본. 게임은 Assets/GameData/ActionScripts 의 .txt 사본을 읽는다
    Weapon/                         플레이어 발사 방식 스크립트
  Pipeline/Vocabulary/   어휘 원장 (C# 카탈로그가 생성, 자동완성 전용)
  Pipeline/Tools/        문서 생성기 둘 + VS Code 확장
  문법서.md  태그사전.html  태그만들기.md  README.md

파서, 검사기는 여기 없다. C# 이다 (Assets/Scripts/ActionScript/Reader/).
```

- 지금은 원본이 없어 `Design/` 폴더도 없다.
- 게임은 `Assets/GameData/ActionScripts` 의 `.txt` 사본을 읽는다. 원본 `.js` 는 `Assets/` 밖에 있고, `액션스크립트_내보내기.bat`(`내부/액션스크립트동기화.py`)이 없는 사본은 만들고 달라진 사본은 덮고 원본이 없는 사본은 지운다. 사본은 어드레서블 라벨 `action_script` 에 묶이고 `ActionScriptReader.PreloadAsync` 가 부팅 때 한 번에 올린다. 원본과 사본은 둘 다 커밋한다. [[액션 스크립트 사본 맞추기]]
- 확장자는 `.js` 다. 내용이 JS 문법은 아니지만 없는 확장자를 지어내지 않는다가 판단 기준이다. 그 값은 경로로 범위를 좁힌 편집기 연결로 치른다.
  - 편집기 연결은 확장 전역이 아니라 `.vscode/settings.json` 의 `files.associations` 다. `**/ActionScript/Design/**/*.js` 하나만 `actionscript` 로 잡는다. 확장 `package.json` 의 `contributes.languages.extensions` 에 `.js` 를 적으면 사용자의 모든 JS 파일이 이 언어가 된다(확장은 사용자 전역에 설치된다).
  - `Pipeline/Tools/*.js` 는 진짜 JS 다(node 가 돈다). 경로가 갈려 있어 연결이 겹치지 않는다.
