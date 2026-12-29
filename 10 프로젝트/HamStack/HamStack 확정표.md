---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 확정표

[PD - 확정표](../../20%20skills/HtmlToUnity/10%20PD/PD%20-%20확정표.md) 의 행을 HamStack 으로 채운 것. `미확인` 이 남으면 해당 Unity 산출물을 시작하지 않는다 (R13).

2026-12-19 사용자가 「HTML 게임 보고 Unity 로 개발」을 지시 = 이관 의사 확정. 아래는 착수 질문의 답을 받는 자리다.

| # | 항목 | 기본값 | 확정값 |
|---|---|---|---|
| 1 | 타깃 플랫폼 | 모바일 | 모바일 (2026-12-19 사용자) |
| 1-b | 구체 플랫폼 | Android | Android (사용자 「이대로」는 아니고 1080x1920 선택. 플랫폼은 기본값 유지) |
| 1-c | 제품명·패키지 | HamStack, `com.<회사>.hamstack` | 제품명 HamStack (프로젝트 설정 이미 HamStack). 패키지 식별자 `com.jinhyeong.hamstack`. 근거는 「빌드 식별자」 표 |
| 2 | 화면 방향 | Portrait | Portrait (사용자) |
| 3 | Canvas Reference | 원본 논리 360x810 의 3배 = 1080x2430 | 1080x1920 (사용자가 표준 세로를 골랐다). 원본 논리 360x810 은 높이 기준 2.37배(=853x1920)로 가운데에 놓고 양옆은 배경으로 채운다. 원본의 `min(w/W, h/H)` 레터박스와 같은 규칙 |
| 3-b | Match Mode | Match Width or Height, 0 (폭) | 1080x1920 기준 Match=1 (높이). 게임 영역은 높이로 맞춘다 (위 3번) |
| 3-c | Canvas Render Mode | ScreenSpace-Camera + UICamera | 기본값 (기본값 유지) |
| 4 | 2D / 3D | 2D | 2D (기본값) |
| 5 | 렌더 파이프라인 | URP 17.3 (이미 깔림) | URP 2D Renderer (프로젝트에 이미 깔림) |
| 6 | 색공간 | 프로젝트 현재값 | 프로젝트 현재값 유지 (Linear) |
| 7 | 리소스 해상도 | 재제작, 4의 배수 | 원본 코드 그림을 같은 코드로 3배(1080/360)로 구워 PNG 로 쓴다. UI 그림 12장은 원본 파일 그대로 (사용자 「코드 그림을 PNG로」 선택) |
| 7-b | 소리 | 원본은 WebAudio 코드 합성. ① 없이 / ④ 런타임 합성 | ① 오디오 없이 (사용자). 의도된 차이로 등재, 호출 자리(`Sfx.Play(key)`)는 남긴다 |
| 8 | 원본 위치 | `<원본>\햄스택\index.html` (코드 제공형) | 확정 |
| 9 | 데이터 소스 | JSON 전용 + Container | JSON + `DataContainer` (CuteDragon `DataLoader/Base`). 판 1000줄은 `Resources/Data/Levels.json`. **지금은 컨테이너 없이 `JsonUtility` 로 직접 읽고 있어 어긋남** |
| 10 | UI 프레임워크·데이터 구조 | CuteDragon 에서 가져온다 | **2026-12-20 정정.** 처음에 「최소 세트(uGUI)」로 적고 직접 짰던 것이 어긋났다. CuteDragon 의 `UIFramework`, `DataLoader/Base`, `Game/Core`, Manager/Management 를 가져온다. 순서는 [[HamStack 프레임워크 이식 계획]] |
| 10-d | 이름과 씬 구성 | CuteDragon 이름, `Main` 계층 | `XxxWindow`·`XxxPopup`·`XxxPanel`, 씬은 CameraRoot/EventSystem/GameInitialize/Obj_Root/UI_Root. 첫 화면은 UI_Root 아래 프리팹으로 미리 올림 |
| 10-b | 프리팹 주인 | 프리팹이 주인 | 기본값 유지. 빌더는 없는 프리팹만 굽는다 |
| 10-c | 로드 방식 | UI = Resources, 그 밖 = Addressables | 창과 데이터는 Resources. 그림은 2026-12-21 에 `Assets/Art/Sprites` 로 옮기고 `Resources/ArtBooks` 의 목록 에셋이 가리킨다. Addressables 는 안 쓴다 (패키지가 없고 에셋이 작다). 의도된 차이 후보: 사람 확인 필요 |
| 11 | 수치 정답지 | 원본 `solve()` 로 1000판 전수 풀이 가능 여부·최단 수를 정답지로 | 원본 `solve()` 를 Node 로 돌려 판마다 최단 해 길이를 정답지로 (`HamStack_Verify/expected.json`, 2026-12-28 지움) |
| 11-b | 채록 범위 | 1000판 전부 (판 한 줄이 데이터라 전수 가능) | 1000판 전부 (사용자 「한 판 코어는 1000판 전부 원본과 같게」) |
| 12 | 합격 기준 | 퀄리티 동일, 규칙은 원본과 diff 0 | 규칙: 1000/1000 판에서 풀이 가능 여부·최단 해 길이가 원본과 같다. 원본 판 데이터로 잰 기준이고, 2026-12-22 에 고친 437판은 [[HamStack 판 다양화]] 를 따른다. 겉: 퀄리티 동일(눈 확인). 범위는 전부(100%) 목표, 완료 선언은 QA 뒤 |
| 13 | 가용 도구 | Unity MCP, 에디터 러너, Browser | Node 24, dotnet 10, Python 3.12, 내장 Browser 있음. UnityMCP(CoplayDev)를 이 프로젝트에만 설치함, 방법은 공용 규칙 [[UnityMCP 를 프로젝트에 깔고 연결하기]]. 이 세션엔 도구로 안 보여 `HamStack_Verify/mcp.py`(2026-12-28 지움)로 `127.0.0.1:8080` 을 직접 호출. 에디터는 사용자가 열어 둔 상태 |

## 빌드 식별자
| 항목 | 값 |
|---|---|
| Company Name | Jinhyeong |
| Product Name | HamStack |
| Package Name (Android) | com.jinhyeong.hamstack |
| 근거 | CuteDragon 이 `com.jinhyeong.cutedragon` 으로 같은 규칙. 패키지명은 소문자. Play Console 앱, Play Games 서비스 자격증명과 같은 값이어야 한다 |
