---
층: 방법
tags: [계통/이펙트, 계통/연출, 계통/검증]
상태: 확정
갱신: 2026-10-31
---

# CD 샌드박스로 스킬 연출 재기

상위: [[CD 스킬 연출]]

`EffectSandbox`(`Scenes/CombatTestScene.unity`, `Game/Test/EffectSandbox.cs`)로 스테이지와 엘피스를 골라 `EffectSandbox.Start(stage, elpisId, reload)` 로 시작한다. 다른 세션과 Unity 를 나눠 쓰니 쓰기 전에 알린다.

| 자리 | 하는 일 |
|---|---|
| 시작 | `EffectSandbox.Start` 는 로딩 화면을 띄운다. `EffectSandbox.IsLoading` 이 false 가 될 때까지 기다린 뒤 쏘고 찍는다 |
| 적 | 웨이브 적은 화면 밖에 길게 늘어선다. 엘피스 앞에 놓고 `StunT` 로 붙잡는다. 기절은 누렇게 번쩍여 색 판정을 틀고, 매 프레임 제자리로 되돌리므로 넉백은 안 보인다 |
| 사단장, 군단장 | `EnemySpawner.SpawnElite` 만 부르지 않는다. `CombatManager.SpawnSandboxElite` 처럼 `VertFormation.NewWave` → `SpawnElite` → `X=BossCamX, Y=HiddenTop` → `AssignElite` 까지 해야 제 패턴이 돈다 |
| 캡처 | `ScreenCapture.CaptureScreenshot` 은 스크래치패드 절대 경로로 찍는다. 매 프레임 걸지 않는다. 꼬리, 잔상 길이는 캡처 없이 점 개수와 화면 길이로 재고, 캡처는 진행도 몇 지점에서 한 장씩만 |
| 틱마다 비워지는 목록 | `SkillEffects.HoldUltimate`, `HoldFoe`, `CombatFxState.EffectList` 는 틱이 비운다. 시험 이벤트는 `EditorApplication.update` 가 아니라 `GameManager.Instance.StartCoroutine` 의 `yield return null` 뒤에 넣는다 |
| 필살기 | `ElpisMgr.Run` 의 게이지를 채우고(`FillGauge`) `CombatMgr.TryCastElpisUltimate()` 로 바로 쏜다 |
| 동작 확인 | 스킬마다 기본, 해금 전부, 각성을 주고 `DamageLog` 의 출처별 합(`_sourceDict`, 리플렉션) 차이와 적 상태 수를 센다. 1단계 적은 한 방에 죽어 감전, 젖음, 겁먹음이 0 으로 나오니 처음 본 적 체력을 800 쯤으로 올린다. 딸린 탄은 프리셋 이름이 피해 출처라 출처 이름으로 동작이 돌았는지 가린다 |
| 끝 | 프레임 상한을 풀었으면 `targetFrameRate`, `vSyncCount` 를 되돌린다 [[CD 봇 배속을 안 되돌리면 timeScale 이 TimeManager 에 저장돼 빌드까지 빨라진다]] |
