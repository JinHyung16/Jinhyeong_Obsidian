---
분류: 양식
성격: 방향
tags:
  - devunity
  - 양식
---

# 플랫폼별 UI 프리팹

상위: [양식 - UI 프리팹](양식%20-%20UI%20프리팹.md)

확정표 3행이 정하는 것.

| 확정표 3행 | `SafeArea` 적용 변 | CanvasScaler | 비고 |
|---|---|---|---|
| 모바일 세로 | `Vertical`(상, 하) | 1080×1920, Match 0 | 좌우까지 물리면 화면이 괜히 좁아진다 |
| 모바일 가로 | `All` | 1920×1080, Match 1 | 펀치홀이 좌우에 온다 |
| PC 가로 | `All`(노치 없어 무해) 또는 `None` | 1280×720, Match 0.5 | 에디터 Game 뷰는 `Screen.SetResolution` 을 안 따른다. 하네스가 뷰 크기를 따로 잡는다 |
| 태블릿 | 세로/가로 위 규칙 | 확정표 값 | 4:3 과 18:9 양 극단에서 찍는다 |

CanvasScaler 값은 `CommonConfig.UI` 한 곳에 둔다([양식 - CommonConfig](양식%20-%20CommonConfig.md)). 이유: 창마다 다르게 두면 해상도를 바꿨을 때 일부 화면만 따라온다.
