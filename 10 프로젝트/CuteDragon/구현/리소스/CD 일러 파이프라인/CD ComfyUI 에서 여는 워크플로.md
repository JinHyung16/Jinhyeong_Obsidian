---
층: 방법
tags: [계통/아트, 계통/리소스]
상태: 초안
갱신: 2026-12-05
---

# CD ComfyUI 에서 여는 워크플로

상위: [[CD 일러 파이프라인]]

| 파이프라인 | 워크플로 이름 | 하는 일 |
|---|---|---|
| 일러 | `2d_Subculture_Character` | 1패스, 4x, 2패스, 4x 줄임, 얼굴 다시 그리기까지 한 줄 |
| 인게임 SD | `2d_SD_TopDown_Character` | 실루엣 틀 img2img. 4프레임 시트는 `dg_sdanim.py` 가 한다 |

- 켜는 곳: `D:\ComfyUI\ComfyUI_Open.bat` 더블클릭 한 번이면 된다. 서버가 꺼져 있으면 가벼운 설정으로 켜고 준비되면 브라우저(`http://127.0.0.1:8188`)를 연다. 켜져 있으면 브라우저만 연다.
- 서버 파일은 둘뿐이다. `ComfyUI_Open.bat`(켜기와 열기, 가벼운 설정: VRAM 2GB 를 게임 몫으로 남기고 끝나면 모델을 내린다)과 `stop_server.bat`. 워크플로는 bat 하나당 하나가 아니다. bat 은 서버만 켜고 워크플로는 화면에서 고른다.
- 여는 곳: ComfyUI 화면에서 `w` 키(왼쪽 사이드바 「워크플로」) 를 누르고 이름을 클릭한다. 파일은 `D:\ComfyUI\ComfyUI_windows_portable\ComfyUI\user\default\workflows\` 에 있다.
- 만드는 곳: `D:\ComfyUI\scripts\export_workflows.py`. 파이프라인을 고치면 이 스크립트도 고치고 다시 돌린다.
- 일러 얼굴 자르기 자리는 2496x3648 기준 시작값(x 952, y 215, 한 변 592)이다. 그림에 맞춰 얼굴 자르기와 붙이기 노드의 x, y 를 같이 고친다. SD 틀 그림은 `input\sd_topdown_template.png` 이다.
