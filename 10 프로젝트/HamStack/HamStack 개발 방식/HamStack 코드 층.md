---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 코드 층

상위: [[HamStack 개발 방식]]

`<프로젝트>/Assets/Scripts` 아래 여섯 폴더다. 안쪽 층은 바깥 층을 모른다.

| 폴더 | 하는 일 | 엔진을 쓰나 |
|---|---|---|
| `Core` | 규칙, 판 데이터 읽기, 풀이기, 등급 식 | 안 쓴다. 엔진 밖에서도 컴파일된다 |
| `Meta` | 저장, 지갑, 집, 상품, 설정값 | 저장과 JSON 읽기만 |
| `Online` | 구글 플레이 게임즈 로그인, 클라우드 저장 | 쓴다 |
| `UIFramework` | 창의 종류, 열고 닫기, 겹치는 차례 | 쓴다 |
| `View` | 화면과 창 | 쓴다 |
| `Editor` | 굽기, 저작, 시트 도구. 빌드에 안 들어간다 | 에디터 전용 |

## 고칠 곳

| 바꿀 것 | 파일 |
|---|---|
| 뛰기, 막히는 이유, 장치 규칙 | `Core/PuzzleRules.cs` |
| 되감기, 업어 주기, 막힘 판정 | `Core/PuzzleSession.cs` |
| 등급과 보상 식 | `Core/StageRule.cs` |
| 행동력, 골드, 레벨, 아이템 값 치르기 | `Meta/Wallet.cs` |
| 가구 짓기, 씨앗, 햄스터 얻기와 갈아입기 | `Meta/LobbyModel.cs` |
| 저장하는 값 | `Meta/SaveData.cs`, `Meta/SaveStore.cs` |
| 앱 시작, 화면 전환, 입력, 저장 시점 | `View/GameInitialize.cs` |
| 판 화면 | `View/PlayWindow.cs`, 도움말은 `View/PlayWindow.Tips.cs` |
| 로비 | `View/LobbyWindow.cs`, 위아래 버튼은 `.Hud.cs`, 갈아입기와 가구 모양은 `.Sheet.cs` |

## 지키는 것

- 화면은 `IGameHost` 로만 바깥을 부른다. 창끼리 직접 부르지 않는다.
- 규칙이 쓰는 숫자는 `Core` 에 기본값을 두고, 시작할 때 `GameConst.ApplyStageRule` 이 설정 표의 값으로 채운다.
- 좌표는 원본의 360x810, 왼쪽 위 기준을 그대로 쓴다. 판 안의 자식만 가운데 기준이다.
- 매 프레임 갱신은 `GameInitialize.Update` 하나에서 시작해 창의 `Tick` 으로 내려간다. 창이 저마다 `Update` 를 갖지 않는다.
- 저장은 `Save()` 를 부르면 0.3초 뒤에 한 번 쓴다. 여러 번 불러도 한 번만 쓴다.

## 아직 어긋난 것

- `PlayWindow.cs` 가 1,633줄로 커서 한 파일에 너무 많은 일이 있다.
- Manager 와 Management 를 가르지 않아 `GameInitialize` 에 로직과 화면 전환이 같이 있다. [[HamStack 프레임워크 이식 계획]]
