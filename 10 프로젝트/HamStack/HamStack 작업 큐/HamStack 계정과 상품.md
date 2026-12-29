---
분류: 프로젝트
성격: 독스
tags:
  - devunity
  - 프로젝트
---

# HamStack 계정과 상품

상위: [[HamStack 작업 큐]]

기획은 [[HamStack 계정과 저장]], [[HamStack 골드와 상품]]. 여기는 어디까지 구현됐는지다.

## 계정

| 무엇 | 상태 |
|---|---|
| 게스트 | 됨. 처음 켤 때 저장에 `GuestId` 를 만든다 |
| 구글 플레이 게임즈 로그인 | 코드만. 안드로이드 기기 빌드에서만 켜지고 에디터와 윈도에서는 꺼진다 |
| 클라우드 저장 | 코드만. 저장 게임 `hamstack_save`. 저장 시각이 더 최근인 쪽을 쓴다 |

- 플러그인은 `Assets/GooglePlayGames`, 코드는 `Scripts/Online/AccountService.cs`, 창은 `AccountPopup`.
- 앱 ID 는 Play Console 값이라 `Window > Google Play Games > Setup` 에 넣어야 한다. 아직 안 넣었다.
- `Scripts/Online` 의 `GoogleAuth`, `GoogleConfig` 는 에디터의 시트 도구가 쓴다. 게임 로그인과는 다른 것이다. [[HamStack 데이터 표와 시트]]

## 상품

| 무엇 | 상태 |
|---|---|
| 상품 표 | 됨. `Product` 시트. 표가 없으면 `ProductCatalog.Default()` |
| 사고 받기, 한 번만 사기 | 됨 |
| 결제 | 가짜. `IStore` 를 `FakeStore` 가 채운다. 누르면 바로 받는다 |
| 광고 | 가짜. `ShowAd` 가 바로 보상을 준다 |
| 광고 제거 | 산 기록만 남는다. 광고가 가짜라 달라지는 것이 없다 |

## 출시 전에 할 것

- Unity IAP 와 스토어 상품 등록, 영수증 검증.
- 광고 SDK. `ShowAd` 한 자리만 바꾸면 된다.
- 앱 ID 입력 뒤 기기에서 로그인, 저장, 다른 기기에서 이어 하기 확인.
