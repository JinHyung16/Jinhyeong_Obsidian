---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# UI 프리팹 경로

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

| 대상 | 어디 |
|---|---|
| 창 프리팹 | `Assets/Resources/UI/<경로>/<이름>Window.prefab`: `Resources.Load` 라 Resources 아래여야 한다 |
| 조각 프리팹 | `PrefabAuto` 경로 규칙에 맞춰 |
| 아트 조각(스프라이트) | `_Art/UI/`: 프리팹에 박지 않고 데이터, 스킨이 키로 지정 |

`Resources` 에는 창 프리팹만 두는 것이 기본이다. 이유: `Resources` 는 참조가 없어도 빌드에 통째로 들어간다. "나중에 쓸지도"를 거기 두면 그만큼 용량이 는다.
