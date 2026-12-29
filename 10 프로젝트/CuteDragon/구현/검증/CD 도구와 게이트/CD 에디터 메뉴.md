---
층: 방법
tags: [계통/도구]
상태: 확정
갱신: 2026-11-09
---

# CD 에디터 메뉴

상위: [[CD 도구와 게이트]]

`Tools/<도메인>/<이름>` 2단이 규격이다. 최상위 직속 항목은 두지 않고, 도메인은 코드 폴더와 맞춘다. 이름은 1회성이면 `동사 + 목적어`, 창이면 `대상 + Editor|Explorer|Preview` 다. 줄임말은 안 쓴다.

| 메뉴 | 하는 일 | 코드 |
|---|---|---|
| (메뉴 없음) 전투 시뮬 | 유니티 없이 실제 전투 코드를 dotnet 으로 돌려 판 기록을 TSV 로 낸다. [[CD 전투 시뮬]] | `_DataExporter/내부/전투시뮬/` |
| (메뉴 없음) 스킬 연출 샌드박스 | 테스트 씬(`Scenes/CombatTestScene.unity`, Main 복제에 `EffectTestInitialize` 를 단 씬)에서 Play 로 고른 스테이지, 엘피스로 들어가 `EffectSandbox` 로 쏜다. [[CD 샌드박스로 스킬 연출 재기]] | `Game/Test/EffectSandbox.cs` |
| `Tools/ActionScript/Generate Tags` | 태그 어휘 생성 | `Editor/ActionScript/TagVocabularyMenu.cs` |
| `Tools/ActionScript/Run Tests` | 액션 스크립트 회귀 | `Editor/ActionScript/ActionScriptTests.cs` |
| `Tools/Art/Asset Reference Explorer` | `_Art/**` 참조 역추적, 미사용 목록 | `Editor/Art/AssetReferenceExplorerWindow.cs` |
| `Tools/Art/Spine Animation Tool` | 캐릭터 본 모션 편집, 녹화 | `Editor/Art/SpineAnimationToolWindow.cs` |
| `Tools/Art/Validate Art Setup` | 아트 등록 게이트. 아틀라스의 어드레서블 주소, 라벨, 빌드 포함 누락과 엑셀 표 경로 오타를 오류로, 빈 아틀라스와 Resources, 어드레서블 이중 참조를 경고로 낸다. 빌드는 Addressables 를 굽기 직전에 이걸 불러 오류가 있으면 멈춘다. [[CD 어드레서블]] 「아트 등록 게이트」 | `Editor/Art/ArtBuildValidator.cs` |
| `Tools/Art/Texture Import Editor` | 텍스처, 아틀라스 플랫폼 오버라이드 일괄 편집 | `Editor/Art/TextureImportEditorWindow.cs` |
| `Tools/Stage/Map Prefab Builder` | 맵 프리팹 생성 창. 값을 움직이면 미리보기가 바뀌고 버튼을 눌러야만 프리팹이 써진다. 저장하면 소품이 자동 정렬되고 프리팹 모드에 금지 구역 가이드가 뜬다 | `Editor/Art/StageMapPrefabBuilder.cs`, `StageMapPrefabTools.cs` |
| `Tools/Debug/Cheat Window` | 치트 | `Editor/Test/CheatWindow.cs` |
| `Tools/GameData/Generate Code` (`Ctrl+G`) | 엑셀 → C# 코드젠 | `Editor/DataLoader/SheetLoader/SheetDataSource.cs` |
| `Tools/GameData/Validate Stat Fields` | `StatFieldType` ↔ `StatSnapshot` 1:1 게이트 | `Editor/Stats/StatFieldGate.cs` |
| `Tools/UI/Capture Board Current`, `Seed A`, `Seed B`, `Store Seed A`, `Store Seed B` | 화면 판. [[CD 화면 판 도구]] | `Editor/Test/UICaptureBoard.cs` |
