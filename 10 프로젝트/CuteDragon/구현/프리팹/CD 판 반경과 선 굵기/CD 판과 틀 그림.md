---
층: 방법
tags: [계통/프리팹]
상태: 확정
갱신: 2026-10-01
---

# CD 판과 틀 그림

상위: [[CD 판 반경과 선 굵기]]

`_Art/UI/Common` 의 판 그림이다. 모드와 보더는 각 그림의 `.meta` 가 정본이고 아래는 그 요약이다.

| 그림 | 모드 | 9-slice 보더, 크기 | 픽셀당 단위 |
|---|---|---|---|
| `ui_rectangle_bg_01`, `ui_rectangle_frame_01` | Multiple | 24, 128 | 100 |
| `ui_rectangle_bg_02` | Multiple | 48, 256 | 200 |
| `ui_circle_bg_01`, `ui_circle_frame_01` | Multiple | 0, 128 | 100 |
| `ui_notch_frame_01` | Multiple | 24, 128 | 100 |
| `ui_card_bg_01`, `ui_card_frame_01` | Single | 44 | |
| `ui_capsule_bg_01`, `ui_capsule_frame_01` | Single | 31 | |
| `ui_button_frame_02`, `ui_button_edge_01` | Single | 30 | |
| `ui_hexagon_bg_01`, `ui_hexagon_frame_01` | Single | 32 | |
| `ui_rectangle_panel_01` | Single | 54 | |

- 전부 순백 + 알파다. 색은 `Image.color` 와 `UIGradient` 가 준다.
- `ui_rectangle_bg_02` 는 `bg_01` 의 같은 판을 두 배 해상도로 그린 것이라 픽셀당 단위가 200 이다. 배수가 같으면 `frame_01` 과 반경이 맞는다.
- `_Art/UI/Common` 은 `_Art/_Atlas/UIIcon.spriteatlasv2` 에 폴더 packable 로 들어 있다. 파일을 `Common` 에 넣으면 자동으로 물리니 아틀라스를 새로 만들지 않는다.
- 새 그림을 받으면 임포트 모드가 사용자가 넣은 그대로인지, 프리팹이 문 스프라이트가 None 이 아닌지부터 확인한다.
