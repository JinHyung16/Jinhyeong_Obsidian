# SlayerDog 기술

상위: [[SlayerDog 스펙]]

| 분류 | 사용 |
|---|---|
| 엔진 | Unity 6000.3, URP 17.3 |
| 데이터 | `_DataExporter/GameData/*.js` → `node export.js` → `Assets/Resources/GameData/*.json` + 생성 클래스 |
| 검증 | `RunLoopCheck`: `Temp/runloop.request` 에 `<god|mortal>:<초>:<주인공>:<탭>:<맵>:<시드>`. 필멸은 빨리 감기(카메라 끔, 1/30초) + `Temp/runloop_results.tsv` 한 줄 |
| 빌드 스모크 | `SlayerDog.exe -autostart -logFile <경로>`: 로비 준비 즉시 월드 진입. 진입 경로를 클릭 없이 Player.log 로 본다. 배치 빌드: `Unity.exe -batchmode -quit -projectPath . -executeMethod Jinhyeong_GameData.Editor.BuildRunner.BuildWindows` (에디터가 꺼져 있을 때) |
| 해금 | 맵: 앞 맵 클리어. 캐릭터: 시바 · 셰퍼드 · 푸들 시작, 나머지 출신 맵 클리어 (SaveData) |
