---
층: 방법
tags: [계통/도구]
상태: 확정
갱신: 2026-11-09
---

# CD 게이트 돌리는 법

상위: [[CD 도구와 게이트]]

| 게이트 | 어디서 |
|---|---|
| DB 이름 (소문자, snake, 줄임말, 시트명, 파일명, enum 값) | `_DataExporter/내부/게이트/`, README 에 절차 |
| 스탯 필드 ↔ `StatFieldType` 1:1 | Unity `Tools/GameData/Validate Stat Fields` |
| 액션 스크립트 회귀 | Unity `Tools/ActionScript/Run Tests`, 데이터를 먼저 올려야 한다 ([[CD 검증]]) |
| 액션 스크립트 태그 추가, 확인 | `_DataExporter/ActionScript/태그만들기.md` |
| 빌드 | `dotnet build Assembly-CSharp.csproj`, `Assembly-CSharp-Editor.csproj` |
