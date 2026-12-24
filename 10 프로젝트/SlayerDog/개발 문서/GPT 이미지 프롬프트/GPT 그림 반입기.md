---
분류: 작업 문서
게임: SlayerDog
tags:
  - SlayerDog
  - 아트
  - 프롬프트
---

# GPT 그림 반입기

상위: [[GPT 이미지 프롬프트]]

반입기 `_DataExporter/tools/import_gpt_sheet.py`.

GPT 에서 받은 시트를 그대로 넣으면 게임 규격으로 맞춘다. 먼저 미리보기만 쓰고, 눈으로 본 뒤 `--apply`.

| 하는 일 | 명령 (저장소 루트에서) |
|---|---|
| 톤앤매너 앵커 만들기 | `python _DataExporter/tools/import_gpt_sheet.py anchors` |
| 3방향 idle 시트 반입 (2-3) | `python _DataExporter/tools/import_gpt_sheet.py idle <키> <시트.png>` |
| 걷기 시트 반입 (2-4, 3행 × 4열) | `python _DataExporter/tools/import_gpt_sheet.py walk <키> <시트.png>` |
| 방향 한 줄만 받았을 때 | `python _DataExporter/tools/import_gpt_sheet.py walk <키> <줄.png> --dir side` (`down`, `up`, `side`) |
| Sprites 에 반영 | 위 명령 끝에 `--apply` |
| 도구 자체 검사 | `python _DataExporter/tools/import_gpt_sheet.py selftest` |

미리보기는 `_DataExporter/preview/gpt_import/<키>/` 에 나온다. `report.png` 가 위쪽 줄 = 기준 idle, 아래 = 새 프레임이고, 터미널에는 프레임마다 "기준과 몇 % 다름" 이 찍힌다. "캐릭터가 달라짐"(35% 초과)이나 "앞 프레임과 같음"(1% 미만)이 뜨면 그 시트는 GPT 에 다시 받는다.

| 단계 | 반입기가 하는 일 |
|---|---|
| 지우기 | 마젠타(또는 투명) 배경 제거. 배경색이 캐릭터 색(밝은 외곽선 등)과 비슷하면 멈추고 마젠타로 다시 받으라고 한다 |
| 자르기 | 칸 크기가 256 이 아니어도 256 으로 맞춘다 |
| 맞추기 | 기존 idle 의 키, 가운데, 바닥선에 맞춘다. 방향 안의 프레임은 같이 움직여 위아래 뜀(한 도트)이 보존된다 |
| 줄이기 | GPT 도트 격자의 어긋남을 찾아 64 도트로 줄이고 ×4 최근접으로 256 을 만든다 |
| 색 | 걷기는 기존 idle 팔레트로, idle 은 새 그림 자신의 색으로 맞추고 번진 배경색을 지운다 |
| 테두리, 그림자 | idle 은 주인공 밝은 1도트 외곽선과 바닥 그림자를 붙인다 (GPT 에는 요청하지 않았다). 걷기는 기존 그림자를 그대로 쓴다 |
| 이름 | `dog_<키>_idle · idleup · idleside`, `dog_<키>_walk · walkup · walkside` + 0~3 |

- 같은 이름으로 덮어쓰므로 `.meta`(GUID, 피벗, PPU)가 그대로 남아 프리팹, 스킨 참조가 끊기지 않는다. 새 이름이 생길 때만 `python _DataExporter/tools/build_meta.py`.
- 한계: GPT 의 도트가 64 격자와 안 맞으면 1도트 선이 일부 끊긴다. 4×4 다수결과 팔레트 맞추기로 정리하지만, 미리보기에서 눈으로 거른다.
- 배경 장식, 재화, UI 는 이 반입기 대상이 아니다. 받으면 같은 방식으로 따로 맞춘다.
