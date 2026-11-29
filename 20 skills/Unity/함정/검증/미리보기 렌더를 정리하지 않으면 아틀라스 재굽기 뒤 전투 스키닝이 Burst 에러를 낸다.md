---
층: 함정
tags: [계통/검증, 계통/아트]
---

# 미리보기 렌더를 정리하지 않으면 아틀라스 재굽기 뒤 전투 스키닝이 Burst 에러를 낸다

## 요약

`execute_code` 에서 `PreviewRenderUtility.InstantiatePrefabInScene` 으로 스키닝 캐릭터를 띄운 뒤 시간 초과나 예외로 `Cleanup()` 이 안 돌면, 프리팹 이름의 미리보기 씬과 `SpriteSkin` 복사본이 에디터에 남는다.
그 상태로 아틀라스가 다시 구워지면(그 폴더 그림 커밋을 받는 등) Play 전투에서 에러가 줄줄이 찍힌다. 렌더한 회차와 에러가 난 회차가 달라 원인을 잇기 어렵다.
렌더는 한 번마다 `try/finally` 로 `Cleanup()` 하고, 끝에 게임 씬 밖 `SpriteSkin` 이 0 인지 센다.

## 실패 신호

| 증상 | 원인 |
|---|---|
| 전투에서 Burst `SkinDeformBatchedJob` 이 `Index 1065353216 is out of range` 를 줄줄이 찍고 `Invalid worldAABB` 가 뜬다 | 남은 `SpriteSkin` 복사본이 재굽기 뒤 낡은 인덱스를 든다. 1065353216 은 1.0f 의 비트다 |

## 설계

| 자리 | 하는 일 |
|---|---|
| 렌더 코드 | 렌더 한 번마다 `try/finally` 로 `Cleanup()` |
| 측정 끝 | `Resources.FindObjectsOfTypeAll<SpriteSkin>()` 로 게임 씬 밖 복사본이 0 인지 본다 |
| 남았으면 | 그 미리보기 씬의 루트를 지우고 `EditorSceneManager.ClosePreviewScene` 한다 |

관련: [[검증]]

구현 예: [[DG 미리보기 렌더를 정리하지 않으면 아틀라스 재굽기 뒤 전투 스키닝이 Burst 에러를 낸다]]
