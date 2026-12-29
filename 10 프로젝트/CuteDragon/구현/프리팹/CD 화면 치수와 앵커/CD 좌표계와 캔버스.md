---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 좌표계와 캔버스

상위: [[CD 화면 치수와 앵커]]

| 항목 | 값 |
|---|---|
| Unity Canvas Scaler | `Scale With Screen Size` / Reference 1080 x 1920 / Expand |
| 전투 좌표계 (`CombatContext`) | 1208 x 2160 |

- 캔버스 설정은 절대 바꾸지 않는다. 기존 프리팹 전부가 1080x1920 Expand 다.
- UI 와 전투는 좌표계가 다르다. UI 는 캔버스 스케일러가, 전투는 `ViewW/ViewH` 와 `FitToCamera` 가 잡는다. 한쪽 수치를 다른 쪽에 옮기지 않는다.
- 루트 Canvas 의 `renderMode` 는 런타임에 `ScreenSpaceCamera` + `UICamera` 다. 에디터에서 프리팹을 열면 프리팹에 저장된 값이 보이므로 인스펙터 값이 런타임과 달라도 정상이다. 확인은 Play Mode 에서 `Canvas.renderMode` 를 읽는다. 좌표 계산과 레이캐스트는 이 모드를 탄다 ([[CD 프리팹 함정]]).
