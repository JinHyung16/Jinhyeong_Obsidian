---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-28
---

# CD 창 풀과 번역 키 함정

상위: [[CD 프리팹 함정]]

- 결과 창, 팝업은 한 번 만들면 풀에 남는다. Play 중 프리팹을 고치면 다음 판에도 옛 모양이 보인다. 고친 뒤 확인은 Play 를 껐다 켜고 한다(2026-10-20 결과판).
- `LocalizeText` 는 글자가 아니라 직렬화된 키를 읽는다. 복제한 라벨은 키를 바꿔야 한다. 2026-10-28 부터 키 이름 문자열 `_key` 를 저장한다(옛 정수 hash 아님). 키를 지우거나 이름을 바꾸면 프리팹 YAML 을 `_key: 이름` 으로 grep 해 잔재를 찾는다.
- UI 에 붙인 Animator 는 cullingMode 를 AlwaysAnimate 로 둔다. CullCompletely 면 Renderer 가 없는 UI 노드라 normalizedTime 이 0 에서 안 움직인다(2026-10-28 RedDot).
- 기존 창 프리팹을 복사해 창 스크립트를 갈아 끼우면 `BaseWindow` 의 `_canvas`, `_motion`, `_windowType` 이 빈다(「넣고 안 물린 표시」). 원본 컴포넌트의 `SerializedObject` 를 돌며 경로가 같은 노드로 옮겨 잇는다.
