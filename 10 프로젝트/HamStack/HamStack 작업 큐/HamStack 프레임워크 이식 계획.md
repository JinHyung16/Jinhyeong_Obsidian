---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 프레임워크 이식 계획

상위: [[HamStack 작업 큐]]

규칙은 [[CuteDragon 에서 가져올 것]], [[이름 짓기와 씬 구성]]. 이 문서는 HamStack 이 어디까지 왔는지다 (2026-12-20).

## 현재와 목표

| 갈래 | 지금 | 목표 |
|---|---|---|
| 창 프레임워크 | `UIFramework` 최소본(`WindowType`·`WindowKey`·`BaseWindow`·`WindowManagement`·`CButton`) | CuteDragon `UIFramework` 를 가져와 대체 (밴드, 풀, 모션) |
| 화면 | 프로필 창만 프리팹(`Resources/UI/Popup/MeWindow`). 나머지는 옛 `UiLayer` 로 코드 조립 | 전부 프리팹. 코드는 값만 |
| 데이터 | `JsonUtility` 로 직접 읽음, `HomeInfo` 등 | `DataContainer` + `GameRoot` 접근자, `GameData/*.json` |
| 로직과 UI 조종 | `GameInitialize` 한 클래스에 몰림 | Manager(순수 C#) / Management(UI) 분리 |
| 씬 | CameraRoot, UICamera, EventSystem, GameInitialize, Obj_Root, UI_Root | 같다. 첫 화면 프리팹을 UI_Root 아래에 |

## 이름 바꾸기 (2026-12-20 끝남)

코드, 프리팹 에셋, 씬 인스턴스까지 바꿨고 실행해 집→판→집, 프로필 창 열기를 확인했다. 남은 것: `Home` 이라는 멤버 이름(`GameInitialize.Home`, 그림 폴더 `Resources/Art/Home`)은 그대로 뒀다. 그림 폴더 이름은 아틀라스 설정과 묶여 있어 따로 바꾼다.

| 지금 | 바꿀 이름 |
|---|---|
| `HomeScreen`(+`.Hud`, `.Sheet`), `HomeHam` | `LobbyWindow`, `LobbyHam` |
| `StageMapScreen` | `StageMapWindow` (판 정보 창은 `StageInfoPopup`) |
| `PlayScreen` | `PlayWindow` (결과 `ResultWindow`, 되살리기 `RevivePopup`) |
| `EnergyWindow`, `GoldWindow` | `EnergyPopup`, `GoldPopup` |
| `MeWindow` | `ProfilePopup` (프리팹 `Resources/UI/Popup/ProfilePopup`) |
| `HomeModel`, `HomeInfo` | `LobbyModel`, `LobbyInfo` |

## 순서

1. 이름 바꾸기 (코드, 프리팹, 씬 인스턴스).
2. 로비 창을 프리팹으로 저작하고 `UI_Root` 아래에 미리 올린다. (끝남: 틀. 안의 가구 그림, 빈자리 점 고리, 씨앗 값 말풍선, 돌아다니는 햄스터는 컴포넌트 프리팹(`Resources/UI/Components/Lobby*`)으로 뺐다. 갈아입기·모양·새 친구 시트도 프리팹으로 옮겼다)
3. 스테이지 지도, 판, 행동력·골드 창을 프리팹으로 옮긴다.
4. 데이터를 컨테이너로 옮긴다.
5. Manager/Management 로 가른다.
6. CuteDragon `UIFramework` 원본으로 대체할지 정한다 (지금 최소본과 비교).

## 글꼴

- 원본의 손글씨 `hand.woff2`(감자꽃마을, 한글 2350자뿐)를 버리고 CuteDragon 과 같은 세트로 갈아탔다. 한글은 NotoSansKR Medium, 한글 없는 숫자 글자는 LilitaOne. 파일은 `Assets/Resources/Fonts/` (Bold 도 같이 들어 있으나 기본은 Medium).
- `UiKit.Label` 이 글자 값으로 글꼴을 고르고(`IsNumeric`), 옛 1.25배 크기와 겉선은 없앴다. 이미 만든 프리팹 144개 글자는 `HamStack/Migrate Fonts` 로 한 번에 바꿨다.
- 공용 규칙은 [[폰트 쓰는 규칙]] 의 「기본 글꼴 세트」.
- 확인한 것: 로비, 갈아입기 시트, 지도 화면 눈으로 확인. 판 화면 글자와 팝업들은 눈으로 안 봤고, Noto 의 줄 높이가 Hand 보다 커서 빠듯한 칸은 잘릴 수 있다. 미측정. 빌드 크기 영향(Noto 6MB 쯤)도 미측정.

## 옛 층 걷어내기

- 코드로 만든 화면 층(`UiLayer`, `UiButton`, `GameInitialize` 의 층 목록, 캔버스 정렬 손질, 씬의 `_canvasRoot` 연결)을 지웠다. 화면은 전부 `WindowManagement` 창이고 입력은 맨 위 창이 받는다. 남은 코드로 만든 화면은 없다.
- 확인한 것: 로비, 지도, 판 입장, 로비 복귀, 골드 팝업 열고 닫기, 콘솔 오류 0.
- 글꼴을 갈 때 지도 창이 지운 겉선을 읽다가 죽었던 것도 고쳤다(그 줄이 남은 곳이 더 있는지는 전체 검색으로 확인, 없음).

## 데이터 표

- Drive `GameData` 시트 6개가 원본이다: Product(7줄), Config(25줄, 코드에 박혀 있던 경제·행동력·가격·열림 판·보상), Stage(1000줄), Furniture(100), Room(20), Skin(34). `Resources/GameData/Product.json`, `Data/Levels.json`, `Art/Home/_info.json` 은 받은 결과다. 게임 코드는 바뀌지 않았다(같은 파일, 같은 모양).
- 도구: `Assets/Scripts/Editor/GameDataSheets.cs`, 메뉴 `HamStack/Sheet/1 Sign in · 2 Push all (시트 없을 때만) · 3 Pull all (전부 받거나 아무것도 안 씀)`. 사본과 만드는 코드는 기획 폴더 `햄스택_기획/gen/` 에 README 와 같이 뒀다.
- 확인한 것: 올린 뒤 전부 받아 백업과 비교해 Levels, 가구, 방, 스킨, 상품이 모두 같다(값 손실 없음). Play 에서 로비, 판 입장, 로비 복귀 정상.
- `GameConst` 는 이제 상수가 아니라 Config 표를 읽는 속성이다(기본값 목록이 같이 있어 파일이 없어도 돈다). 보상 20/40/60 도 `StageRule.Pay` 로 시작할 때 채운다. 새 저장의 처음 골드·행동력은 `SaveStore.Fresh` 가 넣는다. 확인: Play 에서 Config 값(행동력 20, 되감기 75, 보상 40, 색 값 300)이 읽히고 판 입장 정상.
- 안 옮긴 것: 한 판 안의 연출 시간(뛰는 시간, 결과 창 뜨는 때 등)과 화면 칸 크기는 연출이라 코드에 뒀다. 시트 3행 헤더 규약 대신 1행 헤더로 올렸다([[HamStack 원본과 다르게 둔 것]]). 일반 방법은 [[DataFramework - 기획 데이터 시트 이전]].


- 난이도 패턴(몇 판부터 몇 판마다 어려움·매우 어려움)도 Config 6키(`SuperFrom` `SuperEvery` `HardFirst` `HardFrom` `HardEvery` `HardOffset`)로 옮겼다. 규칙 코드 `StageRule` 은 기본값을 들고 시작할 때 `GameConst.ApplyStageRule` 로 채운다. 확인: 1~1000판 전부 옛 식과 난이도가 같다(불일치 0). 키 표에 새 키가 생기면 올리기가 기획자가 고친 줄은 두고 빠진 키만 시트 끝에 붙인다.
