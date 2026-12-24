# HamStack 계정과 상품

게스트로 시작하고 구글로 로그인하면 저장을 Drive 와 이어 쓴다. 광고 제거와 BM 상품은 물건 표 하나(Product)로 돈다.

## 계정

- 처음 켜면 저장에 `GuestId` 를 만든다 (게스트 계정). 화면에는 "게스트 + 앞 6글자".
- 구글 로그인: 브라우저를 열어 동의를 받는 방식 (OAuth 코드 + PKCE, 127.0.0.1 로 돌아옴). CuteDragon 시트 인증과 같은 길. **에디터와 PC 빌드만 된다. 모바일은 아직 막혀 있다** (앱 안 로그인 창이 필요).
- 저장 맞추기: 로그인하면 Drive 앱 전용 폴더(appDataFolder)의 `hamstack-save.json` 과 견줘 더 최근 쪽을 쓴다. 이후 저장이 바뀌면 30초 간격으로 올리고, 앱을 잠시 멈출 때 바로 올린다.
- 게임 안 로그인과 저장은 구글 플레이 게임즈(플러그인 `Assets/GooglePlayGames`, 저장 게임 `hamstack_save`)로 한다. 안드로이드 기기 빌드에서만 켜지고 에디터와 윈도에서는 꺼진다. 앱 ID는 Play Console 값이라 `Window > Google Play Games > Setup`에 넣어야 한다(미설정). 에디터 시트 동기화용 클라이언트 ID/비밀값은 EditorPrefs(`hamstack.google.id`, `hamstack.google.secret`)에만 둔다.
- 코드: `Scripts/Online/` (GoogleConfig, GoogleAuth, DriveSave, AccountService), 창: AccountPopup (프로필 창의 "계정" 버튼).

## 상품(BM)

- 물건 표 `Product`: Id, Kind(Gold/RemoveAds/Bundle), Name, Desc, Price, Gold, Undo, Brave, Once. 기본값은 `ProductCatalog.Default()`.
- 기본 상품: 골드 4묶음(첫 묶음은 도구 2개씩 덤), 광고 제거(한 번), 시작 꾸러미(한 번), 도구 꾸러미. 값(가격, 구성)은 내가 정한 임시값이라 시트에서 고친다.
- 결제는 `IStore`. 지금은 `FakeStore` (누르면 바로 받는다, 원본도 가짜였다). 진짜 결제(Unity IAP, 스토어 등록)는 아직 없다.
- 광고 제거: `SaveData.RemoveAds`. 광고 SDK 가 아직 없어 효과는 없다 (광고 자체가 가짜). 데이터 초기화해도 산 것은 지우지 않는다.
- 창: 골드 묶음은 GoldPopup, 나머지는 ShopPopup (프로필 창의 "상점" 버튼).

## DB(Drive 시트)

CuteDragon 배치를 따른다: 루트 폴더 아래 `GameData` 폴더, 시트 하나가 표 하나. 지금은 `Product` 시트만.
- 메뉴 `HamStack/Sheet/1 Sign in` → 브라우저 동의 (사람이 눌러야 끝난다)
- `2 Push default Product (if missing)` → 시트가 없을 때만 기본 표를 올려 만든다
- `3 Pull Product` → 시트를 CSV 로 받아 `Assets/Resources/GameData/Product.json` 에 쓴다. 게임은 이 JSON 이 있으면 그것을, 없으면 기본 표를 쓴다.
- 코드: `Assets/Scripts/Editor/GameDataSheets.cs`

## 안 한 것 / 안 본 것

- 구글 로그인과 Drive 시트 동기화는 코드만 있고 실제 동의와 호출은 아직 확인 못 했다 (동의를 사람이 눌러야 한다).
- 모바일 로그인, 진짜 결제, 영수증 검증, 광고 SDK.
- 스테이지·가구 같은 나머지 표는 아직 Drive 로 옮기지 않았다.
