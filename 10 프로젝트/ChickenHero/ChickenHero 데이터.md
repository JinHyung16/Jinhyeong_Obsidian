# ChickenHero 데이터 (DB, 세이브, 결제)

상위: [[ChickenHero 기획]]. 규약은 CuteDragon 의 [[CD 데이터 파이프라인]], [[CD 엑셀 시트]], [[CD 세이브]] 를 작게 줄인 것.

## 표 (Drive 가 정본)

`Drive 루트/GameData/<도메인>/XxxData`. 시트를 고치고 Unity `Ctrl+G` → `Assets/Resources/GameData/XxxData.json`.

| 도메인 | 표 | 키 | 참조·주소 |
|---|---|---|---|
| Chicken | ChickenData | Id | ArtPath |
| Farm | DecorData | Id | ArtPath |
| Battle | IngredientData | Id | SkillArt (Skill, SkillArt, Cooldown, Power, Count, Size 열은 2026-12-24 추가, Sky 삭제) |
| Battle | ComboData | Id | FirstIngredientId, SecondIngredientId, IconPath, SkillArt |
| Battle | AugmentData | Id | Skill(SkillKind, 비우면 아무 스킬), Trick(전용 효과) |
| Battle | StageData | Id (= 스테이지 번호) | MinionArt, StrongArt, BossArt, BackArt |
| Hero | EquipmentData | Id (줄 순서가 세이브 칸 순서) | IconPath, Stat |
| Hero | CoreData | Id (= 등급) | |
| Dungeon | DungeonData | Id (줄 순서가 세이브 칸 순서) | IconPath, Kind |
| Dungeon | StageRewardData | Id (= 스테이지 번호) | CoreGrade |
| Shop | ProductData | Id | ProductId(플레이 콘솔 상품 ID), IconPath |
| Constant | ConstantData | ConstantType | |

- 1행 컬럼명(PascalCase, 줄임말 없음), 2행 자료형(`!` = 필수), 3행부터 데이터. `_` 로 시작하는 열은 메모.
- 필수 값이 비거나, 숫자 칸에 글자가 있거나, 첫 열이 겹치면 내보내기가 멈추고 옛 JSON 이 남는다.
- Id 는 세이브가 물고 있다. 출시 뒤에는 바꾸거나 다시 쓰지 않는다. 1번 닭이 처음 주는 닭, 6번 조합이 산탄알(`Build.ShotgunId`).
- 2026-12-18: 새 열이 붙은 표(재료·조합·스테이지·상수)는 Drive 시트를 서식 있는 xlsx 로 덮어써서 맞췄다. 덮기 전에 Drive 내용이 이전 seed 와 같은지 확인했다.
- 2026-12-24: 재료·조합·스테이지·스테이지 보상·던전·상수 표를 새 seed 로 덮고 Shop/ProductData 를 새로 만들었다. 덮기 전 Drive 내용은 이전 seed 와 같았고, 덮은 뒤 `Ctrl+G` 로 받은 JSON 11개가 저장소와 같았다. 이제 `Ctrl+G` 를 써도 된다.
- 2026-12-24: 안 쓰는 데이터를 지웠다. Drive CardData, DungeonData 의 RewardName 열, 옛 버전의 `Resources/CSVData`, `PowerCard_*`·`ChiroData` 에셋. 남은 열은 모두 코드가 읽는다(Id 는 키, `_Description` 은 메모).
- 2026-12-24: 증강 표(AugmentData)를 새로 만들고 재료·조합·상수 시트를 새 값으로 덮었다. 덮기 전 시트는 마지막 커밋과 같았고, `Ctrl+G` 로 받은 JSON 12개가 seed 와 같았다.
- `Ctrl+G` 가 `invalid_grant` 로 실패하면 구글 인증이 만료된 것이다. `Tools/GameData/Google Sheet Settings` 에서 인증을 다시 누른다. 2026-12-17 인증이 7일 만에 만료됐다.
- 저장소의 `GameData_Seed/<도메인>/*.csv` 는 Drive 에 없는 표를 처음 만들 때만 올라간다. Drive 시트를 덮지 않는다.
- 표·컬럼을 늘리면 `Data.cs` 의 행 클래스를 손으로 맞춘다(코드 생성 없음). 상수를 늘리면 `ConstantType` 에도 한 줄.
- 장비와 던전은 세이브가 줄 순서로 센다. 출시 뒤에는 EquipmentData, CoreData, DungeonData 의 줄을 끼워 넣거나 순서를 바꾸지 않고, 부위와 던전은 끝에만 더한다. 코어 등급 수는 바꾸지 않는다.
- 부팅 때 `Data.SelfCheck` 가 상수 누락과 없는 그림 주소를 콘솔에 띄운다.

표에 든 수치는 [[ChickenHero 재료와 조합 스킬 수치]], [[ChickenHero 스테이지 100 수치]], [[ChickenHero 상수와 상품 수치]].

## 세이브 (서버 없음, 기기 안)

`persistentDataPath/LocalData/save.json` + `save.json.sig`(HMAC-SHA256) + `save.bak.json`. 코드는 `SaveFile.cs`, 내용은 `Economy.Save`.

- 서명이 안 맞으면 직전 정상본으로 돌아가고 원본은 `save.json.rejected` 로 남는다. 서명 키가 앱 안에 있어 손편집을 막는 정도다.
- 1.x 에서 올라온 사람은 PlayerPrefs `chickenheroGold` 만 이어받는다.

## 클라우드 세이브 (Play 게임즈 저장된 게임, `CloudSave.cs`)

- Play Console → Play 게임즈 서비스 → 구성에서 "저장된 게임"을 켜고 게시해야 동작한다.
- 로그인하면 `save` 하나를 읽어 합치고, 타이틀·농장에 들어올 때와 앱이 내려갈 때 바뀐 내용을 올린다. 읽기에 성공하기 전에는 올리지 않는다.
- 합치기(`Economy.Merge`): 이 기기 세이브가 그 계정 것이 아니면(새로 깐 경우) 클라우드, 같은 계정이면 `revision` 이 큰 쪽. 광고 제거와 받지 않은 우편(`mails`)은 어느 쪽에 있어도 유지.
- 그래서 새로 깐 뒤 로그인 전에 오프라인으로 한 진행은, 클라우드에 세이브가 있으면 버려진다.
- 에디터에서는 동작하지 않는다. 확인은 폰에서: 골드를 모으고 농장 진입 → 앱 삭제 → 재설치 → 로그인 → 골드가 돌아오는지.

## 결제 (상품 5종, [[ChickenHero 상품 5종 결정]])

- 광고 제거는 비소모성이라 구매 기록은 Google Play 계정에 남는다. 앱을 켜면 `FetchPurchases` 로 다시 받아 광고를 끈다(`Iap.cs`). 서버 DB 가 필요 없다.
- 100원 상품은 소모성이다. 주문 번호(`상품:주문`)로 우편을 만들어 같은 주문이 두 번 와도 한 번만 준다.
- 지급을 저장한 뒤 `ConfirmPurchase` 한다. 확정 전에 꺼지면 다음 실행에 다시 온다.
- 영수증 서명 검증(`GooglePlayTangle`)은 넣지 않았다. 넣으려면 Play Console 의 라이선스 키가 필요하다.
- 환불해도 이미 저장된 광고 제거는 풀리지 않는다.

| 무엇 | 지우고 다시 깔면 |
|---|---|
| 광고 제거 | Play 가 돌려준다 |
| 골드·닭·꾸미기·강화 | Play 게임즈 로그인이 돼 있으면 클라우드 세이브가 돌려준다 |
