---
층: 방법
tags: [계통/세이브]
상태: 확정
갱신: 2026-11-06
---

# 세이브

상위: [[CD 보관함 입구]], 카테고리: 코드

## 요약

1. 세이브는 한 장이다. `SaveManager.SaveFilePath` = `Application.persistentDataPath/LocalData/save.json`(Windows 는 `LocalLow/<회사>/<제품>/`, 이름은 `ProjectSettings.asset` 의 `companyName`, `productName`). `SaveManager.Data`(`SaveData`)가 유일한 인스턴스고 쓰기는 `Save()` 한 곳이다.
2. 세이브에는 서명이 붙는다. 쓸 때마다 `save.json.sig`(HMAC-SHA256)를 같이 쓰고, 그 전 정상 세이브를 `save.bak.json` 과 `save.bak.json.sig` 로 남긴다. 읽을 때 서명이 안 맞으면 `save.json` 을 `.tampered_<시각>` 으로 떼어 두고 `save.bak.json` 으로 돌아간다. 서명 파일이 없는 세이브는 PlayerPrefs `SaveSigned` 가 0 일 때만 받아 준다.
3. 새 계정의 정의는 `SeedNewAccount()` 한 곳이다. 로드한 파일이 없으면(`LoadedFromFile == false`) 부팅이 그것을 부르고, 설정의 계정 삭제는 `SaveManager.WipeFile()` 로 네 파일을 지우고 재부팅해 같은 길을 지난다.

## 규칙

### 적용 경계

| 여기 | 저기 |
|---|---|
| 스키마, 마이그레이션, 초기 계정, 일일 리셋 | 밸런스, 표 값 [[CD 데이터 파이프라인]] (세이브에 안 들어간다) |
| 플레이어가 쌓은 것 | 키를 무엇으로 두나, 왜 `int` 인가 [[세이브 키 Id]] |

다른 매니저를 경유해 세이브를 읽지 않는다 ([[CD UI 레이어 규칙]]). `Data` 필드는 그 필드를 맡은 매니저(`EconomyManager`, `DifficultyManager`, `MissionManager` 등)가 읽고 쓰고, 화면은 그 매니저를 부른다.

### 판단이 필요한 자리

| 갈림길 | 무엇을 보고 고르나 |
|---|---|
| 필드를 더한다 | `SaveData` 에 선언(컬렉션은 초기화식까지). 새 계정 값이 기본값과 다르면 `SeedNewAccount()` 에도 적는다. `SaveData` 새 인스턴스와 필드 단위로 비교해 기본값에 기대는 필드가 맞는지 본다 |
| 파생값인가 | 다른 필드에서 계산되는 것은 저장하지 않는다. `[JsonIgnore]` 를 달고 불러올 때 원본 필드에서 다시 세운다 |
| 자료형을 무엇으로 | 키는 `int`(DB `Id`). 어휘로 갈리면 enum, Newtonsoft 가 세이브의 옛 문자열도 이름으로 읽는다 |
| 이름을 바꾼다 | 필드 이름을 바꿔도 JSON 키는 `[JsonProperty("옛 이름")]` 으로 지킨다 |
| `Version` 을 올리나 | 읽는 모양이 바뀌면 `SaveData.Version`(지금 7)을 올리고, 옛 모양을 읽는 쪽이 그 값을 문턱으로 쓴다(`StageRewardManager.MigrateLegacy` 의 `ModeStrideVersion`). 옛 JSON 문자열 키는 `SaveManager.UpgradeLegacyUnlockKeys` 가 읽기 전에 치환한다 |
| 일일 리셋을 판정한다 | `DailyReset.IsExpired(ticks)`(로컬 날짜 경계). `DateTime.Now` 로 직접 비교하지 않는다 |
| 언제 쓰나 | `MarkReady()` 뒤다. 그 전 `Save()` 는 조용히 무시된다 |
| 새 매니저가 기본값을 채운다 | `SaveManager` 가 뒤 매니저의 구독보다 먼저 `OnSaveLoaded` 를 쏜다. 매니저가 `OnInitialize` 에서 직접 채우고(`WingManager.EnsureDefaults`) 그 뒤 신호도 받는다 |

## 실패 신호

| 증상 | 원인 |
|---|---|
| 새 필드가 재시작하면 사라진다 | `[JsonIgnore]` 다. 직렬화에서 빠지고 에러는 안 난다 |
| 새 계정인데 필드 값이 기획과 다르다 | `SeedNewAccount` 에 없고 `SaveData` 초기화식이 다른 값을 든다 |
| `Save()` 를 불렀는데 파일이 안 바뀐다 | `SaveReady == false`. `MarkReady()` 전이면 조용히 리턴한다 |
| 세이브가 통째로 초기화됐다 | 로드가 예외를 먹고 새 `SaveData` 로 시작했다. 원본은 `save.json.corrupt_<yyyyMMdd_HHmmss>` 로 백업돼 있다. 지우기 전에 본다 |
| 되돌린 세이브가 아니라 그 전 상태로 뜨고 `LocalData` 에 `.tampered_` 파일이 생긴다 | `save.json` 만 되돌려 서명이 안 맞았다. 백업과 되돌리기는 `LocalData` 폴더 통째로(`save.json`, `save.json.sig`, `save.bak.json`, `save.bak.json.sig`) 한다 |
| 측정 뒤 되돌렸는데 실제 세이브에 측정 흔적(스킬, 골드, 클리어, 난이도)이 쌓였다 | 게임이 안 읽는 폴더(`persistentDataPath/save.json` 이나 옛 회사, 제품 폴더)를 백업, 되돌렸다. 경로를 코드로 다시 짜지 말고 측정을 시작할 때마다 Play 안에서 `SaveManager.SaveFilePath` 를 읽어 그 폴더를 백업하고, 되돌리기 전에 실제 파일 크기와 수정 시각이 바뀌었는지 본다. 더럽혔으면 되돌리기도 측정한 세션이 직접 한다 |
| JSON 에 값이 있는데 안 읽힌다 | `ObjectCreationHandling.Replace` 다. 컬렉션은 JSON 이 통째로 이기고 필드 초기화식과 합쳐지지 않는다 |
| 쓰기가 실패했는데 게임은 돈다 | `Save()` 가 예외를 잡아 `Log.Error` 만 낸다. 콘솔을 안 보면 모른다 |
| 새 계통의 처음 주는 것이 세이브에 없다 | 기본값 채우기를 `OnSaveLoaded` 에만 걸었다([[CD 새 매니저는 세이브 신호를 못 받아 기본값이 조용히 빠진다]]) |

## 설계

`Assets/Scripts/Game/System/Save/` 에 스키마 `SaveData.cs`, `DailyReset.cs`, `GameSettings.cs`, IO, 마이그레이션, 초기 계정은 `Assets/Scripts/Manager/SaveManager.cs` 다.

### 초기 계정

`SeedNewAccount()` 가 새 `SaveData` 에 채운다.

| 묶음 | 새 계정 |
|---|---|
| 재화 | `Gold`, `Diamond` 는 `ConstantData` 의 `AccountInitialGold`, `AccountInitialDiamond`, 그 밖의 재화와 지갑은 0 |
| 날개, 계정 | `Wings` = `WingConfigData.WingStartMax`, `AccountLevel` 1, 경험치 0, 닉네임 비움 |
| 성장 | 혈통, 장비, 코어, 엘피스, 정령 보유와 레벨을 비움 |
| 구매 | 패키지, 현금 상품 구매 기록과 상점 리셋 시각을 비움 |
| 튜토리얼 | `TutorialPendingSet`, `TutorialKnownSet` 을 모든 종류로 채운다([[튜토리얼 안 본 목록]]) |
| 해금 | 해금 열람, 신규, 강제 표시를 비운다 |
| 난이도, 스테이지 | 난이도 0, 난이도마다 최고, 선택 스테이지 1 |

### 날개와 계정 레벨

계정 레벨 필드(`AccountLevel`, `AccountExperience`)와 날개 필드(`Wings`, `WingRegenUtcTicks`, `WingDailyResetUtcTicks`, `AdWingCount`)는 `WingManager` 가 직접 셈하고 쓴다. 차오르기를 물을 때마다 셈하는 자리가 거기 하나라서다([[날개와 계정 레벨]]).
