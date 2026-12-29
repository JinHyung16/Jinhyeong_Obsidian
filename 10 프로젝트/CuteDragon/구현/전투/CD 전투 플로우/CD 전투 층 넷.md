---
층: 방법
tags: [계통/전투]
상태: 확정
갱신: 2026-10-01
---

# CD 전투 층 넷

상위: [[CD 전투 플로우]]

층이 넷이다.

| 층 | 무엇 | 실물 |
|---|---|---|
| 상태 | 전투 한 판의 모든 값. 순수 데이터라 유니티 타입이 없다 | `Game/Combat/CombatContext.cs` |
| 로직 | 그 값을 매 프레임 굴린다 | `CombatManager` + `Game/Combat/**` 시스템들 |
| 그림 | 상태를 읽어 스프라이트를 그린다. 상태를 안 고친다 | `Game/World/Combat/CombatRenderer.cs` |
| UI | 창을 열고 입력을 받아 매니저에 넘긴다 | `Management/CombatManagement.cs` |

한 방향이다. UI → 매니저 → 상태, 그리고 렌더러는 상태를 읽기만 한다. `CombatContext` 가 이 게임의 「세이브 아닌 진실」이고, 전투 버그는 거의 다 여기 값이 언제 바뀌는지의 문제다. `ViewW 1208`, `ViewH 2160` 은 전투 좌표계라 UI 캔버스와 다른 축이다.
